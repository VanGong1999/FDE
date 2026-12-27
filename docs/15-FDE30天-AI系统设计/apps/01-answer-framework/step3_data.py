"""Step 3, data: sources, who may see them, freshness and removing personal details.

The pages below are made up. In a real deployment they come from the customer's
document store, with the same fields.
"""
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    id: str
    brand: str
    model: str
    fault: str
    text: str
    warning: str = ""       # safety text that must reach the technician word for word
    replaces: str = ""      # id of an older page this bulletin overrides


@dataclass(frozen=True)
class User:
    name: str
    brands: frozenset       # brands this person is certified to see


PAGES = [
    Page("M-101", "Northwind", "NW-40", "E47",
         "E47 means low refrigerant pressure. Check the service valve is fully open. "
         "Inspect the line set for oil stains. Recharge to the nameplate weight.",
         warning="WARNING: Wear gloves and eye protection when handling refrigerant."),
    Page("M-102", "Northwind", "NW-40", "E12",
         "E12 means the condensate switch is open. Clear the drain line. Reset the float switch.",
         warning="WARNING: Disconnect power before opening the electrical panel."),
    Page("M-201", "Northwind", "NW-60", "E47",
         "E47 on this model means a failed fan capacitor. Test the capacitor. Replace if out of range.",
         warning="WARNING: Discharge the capacitor before touching it."),
    Page("M-301", "Fabrikam", "FB-9", "F03",
         "F03 means ignition failure. Check gas supply. Clean the flame sensor.",
         warning="WARNING: If you smell gas, leave the area and call the gas supplier."),
    Page("B-007", "Northwind", "NW-40", "E12",
         "E12 bulletin: do not reset the float switch until the pan is dry. "
         "Clear the drain line. Dry the pan. Then reset the switch.",
         warning="WARNING: Disconnect power before opening the electrical panel.",
         replaces="M-102"),
]

EMPLOYEE = User("employee", frozenset({"Northwind", "Fabrikam"}))
CONTRACTOR = User("dealer contractor", frozenset({"Fabrikam"}))


def current_pages(pages=PAGES) -> list:
    """Drop any page that a newer bulletin replaces."""
    replaced = {p.replaces for p in pages if p.replaces}
    return [p for p in pages if p.id not in replaced]


def strip_personal_details(work_order: str) -> str:
    """Remove names, phone numbers and street addresses before a work order is indexed."""
    text = re.sub(r"Customer: [^.;]+", "Customer: [removed]", work_order)
    text = re.sub(r"\b\d{3}[-. ]\d{3}[-. ]\d{4}\b", "[phone]", text)
    return re.sub(r"\b\d+ [A-Z][a-z]+ (Street|St|Avenue|Ave|Road|Rd)\b", "[address]", text)
