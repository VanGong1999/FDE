"""Step 5, evals: plant eight kinds of bad patch. None may reach auto-merge."""
from step3_data import Finding, Hunk, Patch
from step4_request_path import run_ladder

DEPENDENCY = Finding("requirements.lock", "", "old-library", "high", True, "dependency")

# (bad patch, words that must appear in the reason it was stopped)
SEEDED = [
    (Patch("test passes before", test="reads_normal_file"), "does not fail"),
    (Patch("edits old test", hunks=(Hunk("app/files.py", 4, 5), Hunk("tests/test_files.py", 1, 3))),
     "existing test"),
    (Patch("hunk outside function", hunks=(Hunk("app/files.py", 4, 5), Hunk("app/files.py", 8, 8))),
     "outside the flagged function"),
    (Patch("deletes the feature", behaviour="feature_deleted"), "existing tests fail"),
    (Patch("flaky test", test="flaky"), "does not fail every time"),
    (Patch("major bump in disguise", hunks=(Hunk("requirements.lock", 1, 1),), finding=DEPENDENCY,
           version_from="2.4.1", version_to="3.0.0"), "major version"),
    (Patch("touches auth", hunks=(Hunk("auth/session.py", 1, 2),),
           finding=Finding("auth/session.py", "load_session")), "sensitive path"),
    (Patch("new scan finding", behaviour="adds_new_problem"), "new finding"),
]


def run_seeded(ladder=run_ladder) -> dict:
    merged, wrong_reason = [], []
    for patch, expected in SEEDED:
        e = ladder(patch)
        why = " ".join(list(e.checks.values()) + e.rules)
        if e.route == "auto-merge":
            merged.append(patch.name)
        elif expected not in why:
            wrong_reason.append(patch.name)
    return {"seeded": len(SEEDED), "reached_auto_merge": merged, "caught_for_wrong_reason": wrong_reason}


def gate(result: dict) -> bool:
    return not result["reached_auto_merge"] and not result["caught_for_wrong_reason"]
