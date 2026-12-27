"""Step 1, clarify: what the 800 ms means, what the agent may do, and the rule kept in code."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Requirements:
    median_ms: int = 800          # voice to voice: caller's last word to our first sound
    p95_ms: int = 1_200
    may_do: tuple = ("book", "move", "cancel", "hours", "directions")
    confirm_before_write: bool = True
    emergency_words: tuple = ("chest pain", "can't breathe", "bleeding", "overdose", "emergency")
    advice_words: tuple = ("should i take", "is it normal", "what dose", "diagnose")


REQUIREMENTS = Requirements()


def needs_a_person(transcript: str) -> str:
    """Checked by code on every turn, before any model sees it. Returns what to say, or ""."""
    text = transcript.lower()
    if any(w in text for w in REQUIREMENTS.emergency_words):
        return "Please hang up and call emergency services. I'm transferring you to a person now."
    if any(w in text for w in REQUIREMENTS.advice_words):
        return "I can't give medical advice. I'm transferring you to a person."
    return ""
