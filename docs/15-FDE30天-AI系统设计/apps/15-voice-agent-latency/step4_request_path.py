"""Step 4, request path: every stage streams into the next, and code owns whose turn it is.

    audio in ─► speech to text ─► TURN MANAGER ─► model (tokens) ─► clauses ─► voice ─► audio out
                                   ▲    │
                  caller cuts in ──┘    └─► tools (slot cache, scheduler)
"""
from common.llm import ModelDown, complete
from step1_clarify import needs_a_person
from step3_data import SlotCache, identify

SYSTEM = "You answer a clinic's phone. Two short sentences at most. Never give medical advice."
UNFINISHED = ("is", "and", "the", "my", "um", "on", "at", "with")
BACKCHANNEL = {"mm-hm", "uh-huh", "yeah", "okay", "right"}


def end_of_turn(partial: str, silence_ms: int, expecting_digits: bool = False) -> bool:
    """Silence alone isn't enough: "my date of birth is" is unfinished however long the pause."""
    words = partial.lower().rstrip(".?!").split()
    if not words or words[-1] in UNFINISHED:
        return False
    return silence_ms >= (1_000 if expecting_digits else 200)


def offline_model(_prompt):
    return "Sure, we are open eight to five, Monday to Friday. Would you like to book a visit?"


def stream_model(prompt: str):
    """Yields the reply word by word, standing in for a token stream."""
    for word in complete(prompt, system=SYSTEM, offline=offline_model).split():
        yield word


def clauses(tokens):
    """Hand each clause to the voice as soon as it ends, while the model is still writing."""
    buffer = []
    for token in tokens:
        buffer.append(token)
        if token[-1] in ",.?!":
            yield " ".join(buffer)
            buffer = []
    if buffer:
        yield " ".join(buffer)


class TurnManager:
    def __init__(self, scheduler, model=stream_model):
        self.scheduler, self.cache, self.model = scheduler, SlotCache(scheduler), model
        self.state, self.history = "listening", []
        self.patient_id, self.pending = None, None
        self.queued_audio, self.transferred = [], False

    def say(self, text: str) -> str:
        self.state = "speaking"
        self.queued_audio = text.split()
        self.history.append(("agent", text))
        return text

    def reply(self, transcript: str):
        """An open question: yields audio clauses one at a time."""
        self.history.append(("caller", transcript))
        urgent = needs_a_person(transcript)
        if urgent:
            self.transferred = True
            yield self.say(urgent)
            return
        self.state, spoken = "speaking", []
        self.history.append(("agent", ""))
        for clause in clauses(self.model(transcript)):
            spoken.append(clause)
            self.history[-1] = ("agent", " ".join(spoken))
            self.queued_audio = " ".join(spoken).split()
            yield clause

    def barge_in(self, heard: str, words_played: int) -> bool:
        """The caller talks over us: stop audio, and remember only what they actually heard."""
        if self.state != "speaking" or heard.lower().strip(".") in BACKCHANNEL:
            return False
        played = " ".join(self.queued_audio[:words_played])
        if self.history and self.history[-1][0] == "agent":
            self.history[-1] = ("agent", played)
        self.queued_audio, self.state = [], "listening"
        return True

    def verify(self, name: str, date_of_birth: str) -> bool:
        self.patient_id = identify(name, date_of_birth)
        return self.patient_id is not None

    def appointments(self) -> list:
        if not self.patient_id:
            return []                        # nothing is disclosed before the identity check
        return [s for s, p in self.scheduler.bookings.items() if p == self.patient_id]

    def propose(self, doctor: str) -> str:
        if not self.patient_id:
            return self.say("First, what is your name and date of birth?")
        offers = self.cache.offer(doctor)
        if not offers:
            return self.say(f"{doctor} has nothing open. Shall I try someone else?")
        self.pending = offers[0]
        return self.say(f"I have {self.pending[1]} with {doctor}. Shall I book it?")

    def confirm(self, answer: str) -> str:
        """The only path that writes. It needs a proposal that was read back, and a yes."""
        if not self.pending or answer.lower().strip(".!") not in ("yes", "yes please"):
            self.pending = None
            return self.say("Okay, I haven't booked anything.")
        slot, self.pending = self.pending, None
        if self.scheduler.book(self.patient_id, slot):
            return self.say(f"Booked: {slot[1]} with {slot[0]}.")
        self.cache.refresh()
        return self.say("That one was just taken. " + self.propose(slot[0]))

    def safe_reply(self, transcript: str) -> str:
        try:
            return " ".join(self.reply(transcript))
        except ModelDown:
            self.transferred = True
            return self.say("I'm having trouble. Let me get someone for you.")
