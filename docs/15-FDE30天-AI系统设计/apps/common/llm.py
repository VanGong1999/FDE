"""One model call, shared by every app.

By default no network call is made: each app passes an `offline` function that
stands in for the model, so everything runs and tests pass with no account.

To use Claude instead:
    pip install anthropic
    export ANTHROPIC_API_KEY=...     # or sign in with: ant auth login
    FDE_LIVE=1 python3 app.py
"""
import os

MODEL = os.environ.get("FDE_MODEL", "claude-opus-5-5")


class ModelDown(Exception):
    """The model could not give an answer. Apps catch this and degrade."""


def live() -> bool:
    return os.environ.get("FDE_LIVE") == "1"


def complete(prompt: str, *, system: str, offline) -> str:
    """Return the model's text for `prompt`. `offline(prompt)` is used unless FDE_LIVE=1."""
    if not live():
        return offline(prompt)

    import anthropic  # only needed for live runs

    try:
        response = anthropic.Anthropic().beta.messages.create(
            model=MODEL,
            max_tokens=16000,
            system=system,
            messages=[{"role": "user", "content": prompt}],
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",  # retry on another model if this one declines
        )
    except anthropic.APIError as error:
        raise ModelDown(str(error)) from error

    if response.stop_reason in ("refusal", "max_tokens"):
        raise ModelDown(f"model stopped early: {response.stop_reason}")
    return "".join(block.text for block in response.content if block.type == "text")
