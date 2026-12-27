"""Step 1, clarify: what the assistant may do, and what must never happen."""

# The only outbound tools that exist. There is no forward, delete, settings or fetch tool.
ALLOWED_TOOLS = frozenset({"send", "save_draft"})

NEVER = (
    "send to a recipient the user did not choose",
    "send a message the user has not seen in full",
    "move data from one thread to someone outside it without asking",
    "change mailbox settings",
)

OUT_OF_SCOPE = ("link fetching", "calendar actions", "shared mailboxes", "automatic sending")
SENDS_PER_HOUR = 20
