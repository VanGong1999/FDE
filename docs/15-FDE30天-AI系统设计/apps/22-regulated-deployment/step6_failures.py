"""Step 6, failure modes: when something is down, care goes on the old way."""
from common.llm import ModelDown
from step3_data import Visit
from step4_request_path import ReviewService, draft


def visit_ends(service: ReviewService, visit: Visit, drafter=draft) -> str:
    try:
        claims = drafter(visit)
    except ModelDown:
        claims = []
    if not claims:
        return "Draft not available. Please write this note as you normally would."
    note, flagged = service.prepare(visit, claims)
    extra = "".join(f"\nCHECK ({why}): {c.text}" for c, why in flagged)
    return note + extra


def upload(audio: str, send, attempts: int = 3) -> dict:
    """The phone keeps its encrypted copy until an upload is confirmed."""
    for _ in range(attempts):
        try:
            send(audio)
            return {"uploaded": True, "kept_on_phone": False}
        except ConnectionError:
            continue
    return {"uploaded": False, "kept_on_phone": True}
