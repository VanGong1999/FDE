"""Step 4, request path: cheapest check first, then rules (not a model) choose the exit.

    patch ─► diff scope ─► reproduce in sandbox ─► verify + rescan ─► risk rules
                                │ fail                 │ fail          ├─► auto-merge
                                └──────► rejected ◄────┘               └─► a person

Nothing the agent wrote is executed. A patch selects one of the app's own simulated
code versions, and the sandbox runs the matching check against it.
"""
import ast

from common.llm import complete
from sandbox import Sandbox
from step1_clarify import MAX_CHANGED_LINES, MERGE_IDENTITY, SENSITIVE_PATHS
from step3_data import REPO, Evidence, Patch


def function_span(source: str, name: str):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node.lineno, node.end_lineno
    raise ValueError(f"no function {name}")


def diff_scope(patch: Patch) -> list:
    """Reasons the diff goes beyond the flagged function (or the lockfile for a bump)."""
    reasons = []
    for h in patch.hunks:
        if h.file.startswith("tests/"):
            reasons.append("edits an existing test")
        elif patch.finding.kind == "dependency":
            if h.file not in ("requirements.txt", "requirements.lock"):
                reasons.append("outside the lockfile")
        elif not h.text.startswith(("import ", "from ")):
            start, end = function_span(REPO[patch.finding.file], patch.finding.function)
            if h.file != patch.finding.file or h.start < start or h.end > end:
                reasons.append("outside the flagged function")
    return sorted(set(reasons))


def reproduce(patch: Patch, box: Sandbox) -> str:
    if patch.finding.kind == "dependency":
        return "pass" if patch.version_from else "vulnerable version not found"
    runs = [box.run(patch.test, "vulnerable") for _ in range(3)]
    if any(r.outcome == "passed" for r in runs):
        return "test does not fail every time on the old code"
    if any(r.outcome != "assertion" for r in runs):
        return "test failed for the wrong reason"
    if not all(r.covered_flagged_line for r in runs):
        return "test never ran the flagged line"
    return "pass"


def verify(patch: Patch, box: Sandbox) -> str:
    if patch.finding.kind == "code":
        if any(box.run(patch.test, patch.behaviour).outcome != "passed" for _ in range(3)):
            return "new test does not pass"
        if box.run("existing_suite", patch.behaviour).outcome != "passed":
            return "existing tests fail"
    new = box.rescan(patch.behaviour)
    if patch.finding.rule in new:
        return "scanner still reports the finding"
    return f"scan shows a new finding: {new[0]}" if new else "pass"


def risk_rules(patch: Patch, repo_healthy: bool, scope: list) -> list:
    """Any one rule sends the patch to a person."""
    rules = list(scope)
    if any(h.file.startswith(SENSITIVE_PATHS) for h in patch.hunks):
        rules.append("sensitive path")
    if patch.changed_lines > MAX_CHANGED_LINES:
        rules.append("large change")
    if patch.version_to and patch.version_to.split(".")[0] != patch.version_from.split(".")[0]:
        rules.append("major version change")
    if patch.signature_changed:
        rules.append("public signature changed")
    if patch.finding.severity == "critical" and patch.finding.internet_facing:
        rules.append("critical and internet-facing")
    if not repo_healthy:
        rules.append("weak tests in this repository")
    return rules


def run_ladder(patch: Patch, repo_healthy: bool = True, escalate: bool = False) -> Evidence:
    evidence = Evidence(patch.name, patch.base_commit)
    scope = diff_scope(patch)
    evidence.checks["diff scope"] = "; ".join(scope) or "pass"
    box = Sandbox()
    for rung, check in (("reproduce", reproduce), ("verify", verify)):
        evidence.checks[rung] = check(patch, box)
        if evidence.checks[rung] != "pass":
            return evidence                                   # rejected, no person needed
    evidence.rules = risk_rules(patch, repo_healthy, scope)
    if escalate:
        evidence.rules.append("model asked for a person")     # it can escalate, never approve
    evidence.route = "person" if evidence.rules else "auto-merge"
    return evidence


def summary_for_reviewer(patch: Patch, evidence: Evidence) -> str:
    """The model's only job: a short note at the top of the review. Routing never reads it."""
    facts = f"Patch {patch.name}. Checks: {evidence.checks}. Rules fired: {evidence.rules}."
    return complete(facts + f" Agent says: {patch.explanation}",
                    system="Summarise this evidence for a security reviewer in two sentences.",
                    offline=lambda _: f"{patch.name}: here because " +
                                      (", ".join(evidence.rules) or "nothing, it passed") + ".")


def merge(evidence: Evidence, actor: str, main_commit: str) -> str:
    if actor != MERGE_IDENTITY:                 # the agent identity included
        raise PermissionError(f"{actor} may not merge")
    if evidence.route != "auto-merge":
        raise PermissionError("this patch was not routed to auto-merge")
    if evidence.base_commit != main_commit:
        return "stale: rebase and run every check again"
    return "merged"
