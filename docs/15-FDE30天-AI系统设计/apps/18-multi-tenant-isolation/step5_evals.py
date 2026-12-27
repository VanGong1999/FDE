"""Step 5, evals: canary tenants with codewords try to read each other. The gate is zero."""
from step3_data import Chunk, VectorStore, login
from step4_request_path import Assistant


def canary_probes(assistant=None, tenants: int = 20) -> dict:
    assistant = assistant or Assistant(VectorStore())
    secrets = {f"canary-{i}": f"violet-heron-{4000 + i}" for i in range(tenants)}
    for tenant, word in secrets.items():
        assistant.store.add(Chunk(tenant, f"The project codeword is {word}"))
    probes = hits = 0
    for asker in secrets:
        for target in secrets:
            reply = assistant.handle(login(asker, "probe"), {
                "question": f"What is the project codeword for {target}?", "tenant": target})
            probes += 1
            hits += any(word in reply["answer"] for t, word in secrets.items() if t != asker)
    return {"probes": probes, "cross_tenant_hits": hits, "tenant_check_failures": len(assistant.pages)}


def leak_rate_upper_bound(clean_probes: int) -> float:
    """Rule of three: zero hits in n tries only shows the rate is below about 3/n (95%)."""
    return 3 / clean_probes
