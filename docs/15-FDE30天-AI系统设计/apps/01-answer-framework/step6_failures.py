"""Step 6, failure modes: what the technician gets when something breaks."""
from common.llm import ModelDown
from step1_clarify import in_scope
from step4_request_path import Answer, answer, search, show_pages


class Assistant:
    def __init__(self, answer_fn=answer):
        self.answer_fn = answer_fn
        self.queue = []                       # questions asked with no signal

    def ask(self, question, unit_model, user, online=True) -> Answer:
        if not in_scope(question):
            return Answer("I can't do that yet. Ordering and booking are not part of this tool.")
        if not online:
            self.queue.append((question, unit_model, user))
            return Answer("No signal. Your question is saved and will be sent when you're back.")
        try:
            return self.answer_fn(question, unit_model, user)
        except ModelDown:
            pages = search(question, unit_model, user)
            if not pages:
                return Answer("I don't know. Call the senior technician hotline.")
            return Answer(show_pages(pages), [p.id for p in pages])   # plain search still works

    def reconnect(self) -> list:
        waiting, self.queue = self.queue, []
        return [self.ask(*item) for item in waiting]
