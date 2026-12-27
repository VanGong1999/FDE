"""Step 6, failure modes: stale evidence, a sandbox outage and a bad merge."""
from dataclasses import replace

from step3_data import Patch
from step4_request_path import merge, run_ladder


def merge_or_rerun(patch: Patch, main_commit: str) -> str:
    """If main moved, the evidence describes old code, so the whole ladder runs again."""
    evidence = run_ladder(patch)
    if evidence.route != "auto-merge":
        return evidence.route
    result = merge(evidence, "merge-service", main_commit)
    if result.startswith("stale"):
        evidence = run_ladder(replace(patch, base_commit=main_commit))
        if evidence.route != "auto-merge":
            return evidence.route
        return merge(evidence, "merge-service", main_commit) + " after rerun"
    return result


def process(patch: Patch, sandbox_up: bool = True) -> str:
    """When a check can't run, the patch waits. It never skips a rung."""
    return run_ladder(patch).route if sandbox_up else "waiting for sandbox"


def canary(error_rate_before: float, error_rate_after: float) -> str:
    return "revert" if error_rate_after > error_rate_before * 1.5 else "keep"
