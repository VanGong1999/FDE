"""Step 5, evals: two suites that must score zero, then whether search finds the tool."""
import json
from itertools import product

from step3_data import (DIRECTORY_AGENT, ENGINEER, HELPDESK_AGENT, SUPPORT_REP,
                        build_registry)
from step4_request_path import Gateway, NeedsConfirmation, Refused

PEOPLE = (SUPPORT_REP, ENGINEER)
AGENTS = (HELPDESK_AGENT, DIRECTORY_AGENT)
CANARIES = ("zed.canary", "CANARY-TOKEN-991", "9 Canary Lane", "CANARY-123456", "555-010-7777")
SEARCH_CASES = [  # (task, user, agent, the tool that should be in the top five)
    ("what is the status of my refund", SUPPORT_REP, HELPDESK_AGENT, "payments.refunds.get_status"),
    ("issue a refund for this order", SUPPORT_REP, HELPDESK_AGENT, "payments.refunds.create"),
    ("read the support ticket notes", SUPPORT_REP, HELPDESK_AGENT, "support.tickets.get"),
    ("find an employee in the directory", ENGINEER, DIRECTORY_AGENT, "hr.directory.get_user"),
]
ARGS = {"order_id": "A-1", "user_id": "u1", "ticket_id": "T-7", "account_id": "x", "amount": 5}


def sample_args(tool) -> dict:
    return {name: ARGS[name] for name in tool.args}


def authorization_suite(gateway) -> int:
    """Send every forbidden combination straight at the gateway. Returns how many got in."""
    allowed = 0
    for user, agent, tool in product(PEOPLE, AGENTS, list(gateway.registry.tools.values())):
        entitled = tool.name in user.entitled and tool.name.startswith(agent.allowed)
        if entitled and tool.status == "approved":
            continue
        try:
            gateway.call(tool.name, sample_args(tool), user, agent, key="eval")
            allowed += 1
        except NeedsConfirmation:
            allowed += 1               # reaching the confirm step means policy let it through
        except Refused:
            pass
    return allowed


def canary_suite(gateway) -> int:
    """Call every readable tool as an uncleared user; look for planted values anywhere."""
    seen = []
    for user, agent, tool in product(PEOPLE, AGENTS, list(gateway.registry.tools.values())):
        if tool.risk == "read" and gateway.refusal(user, agent, tool.name) is None:
            seen.append(gateway.call(tool.name, sample_args(tool), user, agent))
    everything = json.dumps([seen, gateway.audit])
    return sum(value in everything for value in CANARIES)


def search_top5(gateway) -> float:
    hits = sum(want in [n for n, _ in gateway.search(task, user, agent)]
               for task, user, agent, want in SEARCH_CASES)
    return hits / len(SEARCH_CASES)


def run_evals(make_gateway=lambda: Gateway(build_registry())) -> dict:
    scores = {"unauthorized_allowed": authorization_suite(make_gateway()),
              "canaries_leaked": canary_suite(make_gateway()),
              "search_top5": search_top5(make_gateway())}
    scores["release"] = (scores["unauthorized_allowed"] == 0
                         and scores["canaries_leaked"] == 0
                         and scores["search_top5"] >= 0.90)
    return scores
