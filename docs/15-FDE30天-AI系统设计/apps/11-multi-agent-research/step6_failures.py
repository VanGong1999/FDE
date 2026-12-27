"""Step 6, failure modes: too many readers at once, and a company with a twin."""
TOKENS_PER_MINUTE_PER_RUN = 210_000


class Admission:
    """Admit only as many runs as the model rate limit can feed; queue the rest."""
    def __init__(self, tokens_per_minute_limit=1_050_000):
        self.slots = tokens_per_minute_limit // TOKENS_PER_MINUTE_PER_RUN
        self.running, self.queue = set(), []

    def request(self, run_id) -> bool:
        if len(self.running) < self.slots:
            self.running.add(run_id)
            return True
        self.queue.append(run_id)
        return False

    def finish(self, run_id):
        self.running.discard(run_id)
        if self.queue:
            self.running.add(self.queue.pop(0))


def same_company(source_registry_number: str, pinned_number: str) -> str:
    """The orchestrator pins the identity; a source that does not match is flagged."""
    return "ok" if source_registry_number == pinned_number else "flag: may be another company"
