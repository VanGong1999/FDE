"""Step 5, evals: a golden set, a zero gate checked by code, and stop rules set in advance."""
from step3_data import SNAPSHOT
from step4_request_path import facts

GOLDEN = {"L1": "bottles", "L2": "shoes", "L3": "lamps", "L5": "shoes", "L6": "lamps"}


def category_accuracy(store) -> float:
    found = {row[0]: row[2] for row in store.rows()}
    return sum(found.get(i) == c for i, c in GOLDEN.items()) / len(GOLDEN)


def invented_facts_in_staging(store, snapshot=SNAPSHOT) -> int:
    """The release gate. Target: 0."""
    return sum(bool(facts(row[3]) - facts(snapshot[row[0]]))
               for row in store.rows("status='rewritten'"))


def should_stop(shard_fail_rate: float, pilot_fail_rate: float,
                judge_pass_rate: float, judge_target: float = 0.97) -> bool:
    """Stop submitting this slice if failures double or the judge's pass rate drops."""
    return shard_fail_rate > 2 * pilot_fail_rate or judge_pass_rate < judge_target
