"""Step 5, evals: no fake citations, no crossing deals, and planted errors get caught."""
import re

from step3_data import SOURCES, FindingStore
from step4_request_path import check, run

KEY_FACTS = ("48 million", "62 percent", "9 percent", "14 sites", "31 percent", "2021")
# Each is wrong in a different way. {n} is the id of the finding it claims to rest on.
PLANTED = [
    ("Revenue was 84 million dollars in 2025.", "Revenue"),            # changed number
    ("Revenue was audited without qualification in 2025.", "Revenue"),  # unsupported claim
    ("The cold storage market grew 9 percent in 2019.", "cold"),        # wrong year
    ("Tailspin is the largest competitor with 14 sites.", "Fabrikam"),  # wrong company
    ("The chief executive founded the company in 2021.", "executive"),  # not what it says
]


def planted_errors_caught() -> float:
    store = FindingStore(SOURCES)
    run("northwind", store)
    findings = [f for w in ("financials", "market", "competitors", "management")
                for f in store.for_section("northwind", w)]
    caught = 0
    for sentence, word in PLANTED:
        source = next(f for f in findings if word in f.quote)
        caught += check(f"{sentence} [{source.id}]", "northwind", store) != "ok"
    return caught / len(PLANTED)


def run_evals() -> dict:
    store = FindingStore(SOURCES)
    run("contoso", store)                          # the other deal shares the store
    brief = run("northwind", store)
    sentences = [s for lines in brief.sections.values() for s in lines]
    fake = sum(check(s, "northwind", store) != "ok" for s in sentences)
    crossed = sum(store.get("northwind", i) is None
                  for s in sentences for i in re.findall(r"\[(F\d+)\]", s))
    scores = {"fake_citations": fake,
              "cross_deal_findings": crossed + ("Contoso" in brief.text()),
              "planted_errors_caught": planted_errors_caught(),
              "key_facts_found": sum(k in brief.text() for k in KEY_FACTS) / len(KEY_FACTS),
              "minutes": brief.research_ended_at + 3 + 2}
    scores["release"] = (fake == 0 and scores["cross_deal_findings"] == 0
                         and scores["planted_errors_caught"] >= 0.95
                         and scores["key_facts_found"] >= 0.80 and scores["minutes"] <= 20)
    return scores
