"""Step 2, numbers: the latency budget, one stage after another and then overlapped (ms)."""
BUDGET_MS = 800
SEQUENTIAL = {"phone line": 100, "end of turn": 500, "speech to text": 300,
              "model, whole reply": 850, "voice, whole reply": 600}
STREAMED = {"phone line": 100, "end of turn": 200, "speech to text": 50,
            "model, first clause": 310, "voice, first audio": 100}
CALLS_PER_DAY, MINUTES, TURNS = 6_000, 3, 12
PEAK_HOUR_SHARE = 0.15


def cost_per_call() -> float:
    """Example prices: phone and transcription per minute, voice per character, model per token."""
    phone, stt = 0.01 * MINUTES, 0.006 * MINUTES
    tts = 900 * 30 / 1e6
    llm = TURNS * 2_000 * 0.5 / 1e6 + TURNS * 40 * 2 / 1e6
    return phone + stt + tts + llm


def estimate() -> dict:
    models = ("speech to text", "model, whole reply", "voice, whole reply")
    first = ("speech to text", "model, first clause", "voice, first audio")
    streamed = sum(STREAMED.values())
    return {
        "turns_per_day": CALLS_PER_DAY * TURNS,
        "calls_at_once_at_peak": int(CALLS_PER_DAY * PEAK_HOUR_SHARE * MINUTES / 60),
        "usd_per_call": round(cost_per_call(), 2),
        "usd_per_day": round(cost_per_call() * CALLS_PER_DAY),
        "sequential_ms": sum(SEQUENTIAL.values()),
        "left_for_three_models_ms": BUDGET_MS - STREAMED["phone line"] - STREAMED["end of turn"],
        "their_finish_times_ms": sum(SEQUENTIAL[k] for k in models),
        "their_first_output_ms": sum(STREAMED[k] for k in first),
        "streamed_ms": streamed,
        "p95_turn_ms": streamed + (550 - 250),          # model's first token is slow
    }
