"""Step 2, numbers: how many cases it takes to see a regression, and what a run costs."""
import math

from step1_clarify import CHANGES_PER_DAY

BASELINE, NEW = 0.88, 0.85           # the 3-point drop we must catch
FLIP_RATE = 0.06                     # share of cases whose verdict differs between versions
CASES = 600
Z = 1.96 + 0.84                      # 95% confidence, caught 4 times in 5


def half_width(n: int, p: float = BASELINE) -> float:
    """95% noise band on a pass rate, in points."""
    return 1.96 * math.sqrt(p * (1 - p) / n) * 100


def cases_needed_separate() -> int:
    return round(Z**2 * (BASELINE * (1 - BASELINE) + NEW * (1 - NEW)) / (BASELINE - NEW) ** 2)


def cases_needed_paired(flip_rate: float = FLIP_RATE) -> int:
    return round(Z**2 * flip_rate / (BASELINE - NEW) ** 2)


def block_line(n: int = CASES) -> int:
    """Two standard errors of the net change: 12 of 600 cases."""
    return round(1.96 * math.sqrt(FLIP_RATE * n))


def run_cost(n: int = CASES) -> float:
    """Two versions, each answering and being judged, at made-up prices of $3 and $15 per million."""
    answer = (2_000 * 3 + 300 * 15) / 1e6
    judge = (2_500 * 3 + 150 * 15) / 1e6
    return n * 2 * (answer + judge)


def estimate() -> dict:
    return {
        "noise_at_200_cases_points": round(half_width(200), 1),
        "cases_needed_separate_samples": cases_needed_separate(),
        "cases_needed_paired": cases_needed_paired(),
        "block_at_net_loss_of": block_line(),
        "usd_per_run": round(run_cost(), 2),
        "usd_per_month": round(run_cost() * CHANGES_PER_DAY * 22),
        "minutes_per_run": round(CASES * 4 / 50 * 6 / 60),       # 50 in parallel, 6 s each
        "usd_if_people_graded": round(CASES * 2 / 60 * 50),
    }
