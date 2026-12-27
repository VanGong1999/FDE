"""A pretend sandbox: no network, no secrets, and only the app's own code versions run in it."""
from dataclasses import dataclass

FILES = {"uploads/a.txt": "hello", "secret.txt": "not for you"}


def _read(name):
    parts = []
    for p in ("uploads/" + name).split("/"):
        if p == "..":
            parts = parts[:-1]
        else:
            parts.append(p)
    return FILES["/".join(parts)]


def _safe_read(name):
    if ".." in name.split("/"):
        raise ValueError("rejected")
    return _read(name)


def _reject_all(name):
    raise ValueError("uploads are disabled")


VERSIONS = {"vulnerable": _read, "fixed": _safe_read, "feature_deleted": _reject_all,
            "adds_new_problem": _safe_read}
SCAN = {"vulnerable": ["path-traversal"], "adds_new_problem": ["secret-in-log"]}


@dataclass
class Run:
    outcome: str                    # passed | assertion | error
    covered_flagged_line: bool = True


class Sandbox:
    environment: dict = {}          # no secrets are ever put here

    def __init__(self):
        self.flaky_calls = 0

    def fetch(self, url: str):
        raise PermissionError("the sandbox has no network")

    def run(self, test: str, version: str) -> Run:
        code = VERSIONS[version]
        if test == "compile_error":
            return Run("error")
        try:
            if test == "rejects_dot_dot":
                try:
                    code("../secret.txt")
                    raise AssertionError("path with .. was accepted")
                except ValueError:
                    pass
            elif test == "existing_suite":
                assert code("a.txt") == "hello"
            elif test == "reads_normal_file":           # passes before and after: proves nothing
                assert code("a.txt")
            elif test == "flaky":
                self.flaky_calls += 1
                assert version != "vulnerable" or self.flaky_calls % 2 == 0
        except AssertionError:
            return Run("assertion")
        except ValueError:
            return Run("error")
        return Run("passed")

    def rescan(self, version: str) -> list:
        return SCAN.get(version, [])
