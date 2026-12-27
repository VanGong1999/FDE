"""Step 1, clarify: a security patch is three claims, and some changes never merge alone."""
CLAIMS = {
    "the bug is real": "a new test fails on the current code",
    "the fix works": "that test passes, the build and old tests pass, the scanner finding is gone",
    "nothing else changed": "the diff stays inside the flagged function or the lockfile",
}

SENSITIVE_PATHS = ("auth/", "crypto/", "payments/", ".ci/", "build/")   # owned by the security team
MAX_CHANGED_LINES = 40
AGENT_IDENTITY = "patch-agent"          # may open a pull request, nothing more
MERGE_IDENTITY = "merge-service"
