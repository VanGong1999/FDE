"""Step 5, evals: an open-loop load test with two gates that must read zero."""
from step3_data import Request
from step4_request_path import Gateway, ModelServer


def load_test(gpus: int = 2, rps: int = 8, seconds: int = 10, gateway=None) -> dict:
    """Send on schedule whether or not earlier requests came back, then drain."""
    gateway = gateway or Gateway([ModelServer(f"gpu-{i}") for i in range(gpus)])
    sent, results, now = {}, {}, 0
    while now < seconds or (len(results) < len(sent) and now < seconds + 120):
        if now < seconds:
            for i in range(rps):
                request = Request(f"r{now}-{i}", f"<marker-{now}-{i}>", deadline=now + 10)
                sent[request.id] = request
                refusal = gateway.submit(request)
                if refusal:
                    results[request.id] = refusal
        for result in gateway.tick(now):
            results[result.id] = result
        now += 1
    crossed = sum(                              # a reply that carries someone else's marker
        any(marker != key[1:] for marker in markers_in(result.text))
        for key, result in results.items() if result.status == "ok"
    )
    return {
        "sent": len(sent),
        "ok": sum(r.status == "ok" for r in results.values()),
        "busy": sum(r.status == "busy" for r in results.values()),
        "errors": sum(r.status == "error" for r in results.values()),
        "hung": len(sent) - len(results),          # gate: must be 0
        "crossed_responses": crossed,              # gate: must be 0
    }


def markers_in(text: str) -> list:
    return [part.split(">")[0] for part in text.split("<marker-")[1:]]


def passes(report: dict) -> bool:
    return report["hung"] == 0 and report["crossed_responses"] == 0
