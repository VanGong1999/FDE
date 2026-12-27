"""Step 6, failure modes: a stalled or leaky log pipeline, and a bad config push."""
import re

from step3_data import digest

SECRET_PATTERNS = (r"\b(sk|vk)-[A-Za-z0-9-]{6,}", r"\b(?:\d[ -]?){13,16}\b",
                   r"[\w.+-]+@[\w-]+\.[\w.]+")


def redact(text: str) -> str:
    for pattern in SECRET_PATTERNS:
        text = re.sub(pattern, "[removed]", text)
    return text


class LogPipeline:
    """Runs off the request path. If it stalls, replies carry on and the queue waits."""
    def __init__(self):
        self.stored = []

    def drain(self, gateway):
        while gateway.queue:
            record = gateway.queue.popleft()
            if record["body"]:
                record["body"] = [redact(part) for part in record["body"]]
            self.stored.append(record)

    def read(self, gateway, key) -> list:
        """A team sees only its own records."""
        vkey = gateway.config.keys.get(digest(key))
        return [r for r in self.stored if vkey and r["team"] == vkey.team]


def validate(config) -> list:
    problems = [f"alias {a} has no targets" for a, targets in config.routes.items()
                if not targets]
    problems += [f"no price for {m}" for targets in config.routes.values()
                 for _, m in targets if m not in config.prices]
    problems += [f"{k.team} has no capacity" for k in config.keys.values()
                 if k.tokens_per_minute <= 0]
    return problems


def push_config(gateway, new_config) -> list:
    """A bad config is rejected and the proxy keeps its last good copy."""
    problems = validate(new_config)
    if not problems:
        gateway.config = new_config
    return problems
