"""Step 2, numbers: break the bill down, then apply each lever to what the last one left."""
PRICE_IN, PRICE_OUT = 3.0, 15.0            # large model, $ per million tokens (made up)
SMALL_COST = 1 / 6                         # small model costs one sixth
CACHE_READ, CACHE_WRITE, HIT_RATE = 0.10, 1.25, 0.90
CACHED_PREFIX_COST = HIT_RATE * CACHE_READ + (1 - HIT_RATE) * CACHE_WRITE    # 21.5% of full price
NEW_RUNNING_COSTS = 8_000
TAIL_IN, TAIL_OUT = 32_000, 8_000          # 23 small features, left alone

# feature: requests a month, repeated prefix tokens, changing input tokens, output tokens
FEATURES = {
    "support":   dict(requests=6_000_000, prefix=5_000, changing=3_000, out=400),
    "drafts":    dict(requests=2_000_000, prefix=4_000, changing=6_000, out=600),
    "tagging":   dict(requests=7_000_000, prefix=1_300, changing=200, out=100),
    "summaries": dict(requests=1_250_000, prefix=2_000, changing=10_000, out=800),
}


def cost(f, cached=False, batch=False, served=1.0, small=0.0, escalated=0.0) -> float:
    """Monthly dollars for one feature with a given set of levers on."""
    prefix = f["prefix"] * PRICE_IN * (CACHED_PREFIX_COST if cached else 1)
    each = (prefix + f["changing"] * PRICE_IN + f["out"] * PRICE_OUT) / 1e6
    mix = (1 - small) + small * (SMALL_COST + escalated)      # an escalation pays for both models
    return f["requests"] * served * each * mix * (0.5 if batch else 1)


def baseline() -> dict:
    by_feature = {name: round(cost(f)) for name, f in FEATURES.items()}
    total = sum(by_feature.values()) + TAIL_IN + TAIL_OUT
    input_usd = sum(f["requests"] * (f["prefix"] + f["changing"]) for f in FEATURES.values())
    prefix_usd = sum(f["requests"] * f["prefix"] for f in FEATURES.values())
    return {"total": total, "by_feature": by_feature,
            "input": round(input_usd * PRICE_IN / 1e6 + TAIL_IN),
            "repeated_prefix": round(prefix_usd * PRICE_IN / 1e6)}


def ladder() -> dict:
    """Savings per lever, in order, rounded to the nearest $100."""
    features = {k: dict(v) for k, v in FEATURES.items()}
    levers = {k: {} for k in features}

    def bill():
        return sum(cost(features[k], **levers[k]) for k in features) + TAIL_IN + TAIL_OUT

    def caching():
        for k in ("support", "drafts", "tagging"):
            levers[k]["cached"] = True

    def batch():
        levers["summaries"]["batch"] = True

    def trim():
        features["support"]["changing"], features["drafts"]["changing"] = 1_800, 4_000

    def response_cache():
        levers["support"]["served"] = 0.85

    def cascade():
        levers["tagging"].update(small=1.0, escalated=0.05)
        levers["support"].update(small=0.6, escalated=0.10)

    saved = {}
    for name, apply in [("prompt caching", caching), ("batch", batch), ("trim context", trim),
                        ("response cache", response_cache), ("small model first", cascade)]:
        before = bill()
        apply()
        saved[name] = int(round(before - bill(), -2))
    return saved


def estimate() -> dict:
    total, saved = baseline()["total"], ladder()
    net = sum(saved.values()) - NEW_RUNNING_COSTS
    return {"gross_saving": sum(saved.values()), "net_saving": net,
            "new_bill": total - net, "percent_cut": round(net / total * 100)}
