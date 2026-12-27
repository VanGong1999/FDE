"""Step 3, data: the finding, the patch and one evidence record pinned to a base commit.

The repository is made up. Source text here is only parsed, never run.
"""
from dataclasses import dataclass, field

REPO = {
    "app/files.py": """import os

def read_file(name):
    path = os.path.join("uploads", name)
    return open(path).read()

def list_files():
    return os.listdir("uploads")
""",
    "auth/session.py": """def load_session(name):
    return open("sessions/" + name).read()
""",
}


@dataclass(frozen=True)
class Finding:
    file: str = "app/files.py"
    function: str = "read_file"
    rule: str = "path-traversal"
    severity: str = "high"
    internet_facing: bool = True
    kind: str = "code"              # or "dependency"


@dataclass(frozen=True)
class Hunk:
    file: str
    start: int                      # line numbers in the base file
    end: int
    text: str = ""


@dataclass(frozen=True)
class Patch:
    name: str
    hunks: tuple = (Hunk("app/files.py", 4, 5),)
    behaviour: str = "fixed"        # which simulated version of the code this patch produces
    test: str = "rejects_dot_dot"   # which new test came with it
    changed_lines: int = 6
    signature_changed: bool = False
    version_from: str = ""
    version_to: str = ""
    explanation: str = "I fixed the path traversal."     # a claim, never evidence
    finding: Finding = Finding()
    base_commit: str = "c1"


@dataclass
class Evidence:
    patch: str
    base_commit: str
    checks: dict = field(default_factory=dict)      # rung -> "pass" or the failure
    rules: list = field(default_factory=list)       # every routing rule that fired
    route: str = "rejected"                         # rejected | person | auto-merge
