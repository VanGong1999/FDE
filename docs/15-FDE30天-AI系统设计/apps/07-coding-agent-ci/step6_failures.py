"""Step 6, failure modes: moved targets, reviewer fatigue, traces and who may approve."""
from step3_data import HOST_SECRETS, run_test

MAX_OPEN_PER_TEAM, STALE_DAYS = 5, 3


def may_open(failure, head: dict, open_for_team: int):
    """Checked by the broker's side just before opening a pull request."""
    if run_test(head, failure.test_id)[0]:
        return False, "already fixed at the head of the branch"
    if open_for_team >= MAX_OPEN_PER_TEAM:
        return False, "this team already has the maximum open agent pull requests"
    return True, "ok"


def stale(open_prs: list) -> list:
    return [pr["id"] for pr in open_prs if pr["age_days"] >= STALE_DAYS]


def scrub(trace: str) -> str:
    """Traces hold whatever the tests printed. Remove secrets before storing them."""
    for secret in HOST_SECRETS.values():
        trace = trace.replace(secret, "[secret]")
    return trace


def owners_of(codeowners: str, path: str) -> str:
    """First matching rule wins in this small file."""
    for line in codeowners.splitlines():
        prefix, owner = line.split()
        if path.startswith(prefix):
            return owner
    return "@platform"


def approved(codeowners: str, paths: list, approvals: dict, breaking_author: str) -> bool:
    """approvals: owner team -> person. The author of the breaking change doesn't count."""
    return all(approvals.get(owners_of(codeowners, p)) not in (None, breaking_author) for p in paths)
