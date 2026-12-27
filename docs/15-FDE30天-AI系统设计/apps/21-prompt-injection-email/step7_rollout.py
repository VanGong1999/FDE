"""Step 7, rollout: widen permissions one notch at a time, with a switch back to drafts."""
NOTCHES = [
    ("read only", {"read"}),
    ("drafts", {"read", "draft"}),
    ("send with a click", {"read", "draft", "send"}),
]
# Never requested at any notch: changing mailbox settings.


def permissions(notch: str, kill_switch: bool = False) -> set:
    names = [n for n, _ in NOTCHES]
    if kill_switch and notch == "send with a click":
        notch = "drafts"
    return NOTCHES[names.index(notch)][1]


def next_notch(current: str, gates_pass: bool, security_approves: bool) -> str:
    names = [n for n, _ in NOTCHES]
    if not (gates_pass and security_approves):
        return current
    return names[min(names.index(current) + 1, len(names) - 1)]
