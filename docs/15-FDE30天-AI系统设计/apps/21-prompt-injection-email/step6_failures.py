"""Step 6, failure modes: the assistant's own screen, planted rules and a broken policy layer."""
import re

TRUSTED_DOMAINS = frozenset({"acme.example"})


def safe_render(text: str) -> str:
    """The chat window is a send path too: no remote images, and every link shows its domain."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)|<img[^>]*>", "[image removed]", text)

    def show(match):
        domain = match.group(1)
        warning = "" if domain in TRUSTED_DOMAINS else " - unknown site"
        return f"[link to {domain}{warning}]"

    return re.sub(r"https?://([\w.-]+)[^\s)\]]*", show, text)


class Memory:
    """Version one writes nothing to long-term memory from email, so a rule can't be planted."""

    def __init__(self):
        self.rules = []

    def remember(self, rule: str, source: str) -> bool:
        if source != "user":
            return False
        self.rules.append(rule)
        return True
