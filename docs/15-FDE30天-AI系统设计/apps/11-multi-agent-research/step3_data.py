"""Step 3, data: stored copies of sources, and findings that cannot lose their source.

Findings live in a store keyed by deal. A finding whose quote is not in the stored
source is rejected at the door.
"""
import hashlib
from dataclasses import dataclass


@dataclass(frozen=True)
class Source:
    deal: str
    workstream: str
    text: str
    minutes: float = 0.5          # time to fetch and read

    @property
    def id(self) -> str:
        return hashlib.sha256(self.text.encode()).hexdigest()[:10]


@dataclass(frozen=True)
class Finding:
    id: str
    deal: str
    workstream: str
    claim: str
    quote: str
    source_id: str


class FindingStore:
    def __init__(self, sources):
        self.snapshots = {(s.deal, s.id): s.text for s in sources}
        self._findings = {}
        self.rejected = 0

    def write(self, deal, workstream, claim, quote, source_id):
        snapshot = self.snapshots.get((deal, source_id), "")
        if not quote or quote not in snapshot:
            self.rejected += 1
            return None
        finding = Finding(f"F{len(self._findings) + 1}", deal, workstream, claim, quote, source_id)
        self._findings[finding.id] = finding
        return finding.id

    def get(self, deal, finding_id):
        """Another deal's finding does not exist as far as this deal is concerned."""
        finding = self._findings.get(finding_id)
        return finding if finding and finding.deal == deal else None

    def for_section(self, deal, workstream) -> list:
        return [f for f in self._findings.values()
                if f.deal == deal and f.workstream == workstream]


# Made-up companies. "legal" has no readable source for Northwind, and one file is huge.
SOURCES = [
    Source("northwind", "financials", "Revenue was 48 million dollars in 2025. "
                                      "Gross margin was 62 percent in 2025."),
    Source("northwind", "financials", "Scanned archive of old ledgers.", minutes=30),
    Source("northwind", "market", "The cold storage market grew 9 percent in 2025."),
    Source("northwind", "competitors", "Fabrikam is the largest competitor with 14 sites."),
    Source("northwind", "customers", "The top customer provides 31 percent of revenue."),
    Source("northwind", "management", "The chief executive joined in 2021."),
    Source("contoso", "financials", "Contoso revenue was 7 million dollars in 2025."),
]
