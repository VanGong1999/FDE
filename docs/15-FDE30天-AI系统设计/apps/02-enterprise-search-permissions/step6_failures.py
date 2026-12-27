"""Step 6, failure modes: every fallback fails closed."""
from step3_data import EVERYONE, IdentityDown
from step4_request_path import answer

GROUP_CACHE_SECONDS = 300


class Assistant:
    def __init__(self, index, identity, clock):
        self.index, self.identity, self.clock = index, identity, clock
        self.groups = {}          # user -> (groups, fetched_at)
        self.answers = {}         # (question, groups) -> Answer
        self.log = []             # document ids only, never passage text

    def groups_for(self, user: str) -> frozenset:
        cached = self.groups.get(user)
        fresh = cached and self.clock() - cached[1] < GROUP_CACHE_SECONDS
        if fresh:
            return cached[0]
        try:
            found = self.identity.expand(user)
        except IdentityDown:
            return frozenset({EVERYONE})           # only documents open to all staff
        self.groups[user] = (found, self.clock())
        return found

    def ask(self, user: str, question: str):
        groups = self.groups_for(user)
        # Keyed by the groups as well as the question, so one person's answer is
        # never served to someone with different access.
        key = (question.strip().lower(), groups)
        reply = self.answers.get(key)
        if reply is None or not all(self.index.sources.can_open(user, d) for d in reply.sources):
            reply = answer(self.index, user, question, groups)
            if reply.sources:
                self.answers[key] = reply
        self.log.append((user, tuple(reply.sources)))
        return reply


def overshared(sources, sensitive_words=("salary", "review", "offer price", "confidential")) -> list:
    """Pre-launch audit: sensitive-looking documents that the whole company can open."""
    return [d.id for d in sources.docs.values()
            if EVERYONE in sources.effective_acl(d.id)[0]
            and any(w in (d.title + " " + d.text).lower() for w in sensitive_words)]
