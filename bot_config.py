"""
Settings for the bot, all in one place.

Every value can be overridden with an environment variable of the same name
(on GitHub Actions: a repository variable under Settings -> Secrets and
variables -> Actions -> Variables). To move the bot to a newer model, change
the default here or set the variable; nothing else names a model.
"""

from __future__ import annotations

import os
from datetime import date, datetime, timezone


def _env(name: str, default: str) -> str:
    value = os.getenv(name, "").strip()
    return value or default


# Models (litellm names). FORECASTER_MODEL makes the submitted forecasts.
FORECASTER_MODEL = _env("FORECASTER_MODEL", "anthropic/claude-fable-5-2")
# Used instead of the forecaster when the credit cannot keep the full tier up (see budget.py).
ECONOMY_MODEL = _env("ECONOMY_MODEL", "anthropic/claude-opus-5-5")
# Research, summaries, output parsing, and the forecaster on the minimal tier.
HELPER_MODEL = _env("HELPER_MODEL", "anthropic/claude-sonnet-5-5")

# A model being considered as a replacement for the forecaster. It only makes
# shadow forecasts ("candidate" in SHADOW_FORECASTS), so it can be compared
# with the forecaster on the same questions before anything is switched.
# When you change this to a different model, the earlier candidate's scores
# stay in the data under the same slot names: note the date of the change.
CANDIDATE_MODEL = _env("CANDIDATE_MODEL", "anthropic/claude-opus-5-6")

# Prices for models the installed litellm does not know yet: each new model is
# charged like the listed older one (same list price). Without this the cost
# tracker would count their calls as free.
PRICE_LIKE = {
    "claude-opus-5-6": "claude-opus-5-5",
    "claude-sonnet-5-6": "claude-sonnet-5-5",
}

# Prompt used by the third submitted forecast. "template" turns the experiment off.
CHALLENGER_VARIANT = _env("CHALLENGER_VARIANT", "base_rate_first")

# Shadow forecasts are made and logged but never submitted. They exist to
# compare cheaper setups against the forecaster on the same research.
# Format: comma-separated "kind:count"; kinds are candidate, economy, helper, forecaster_medium.
# Until 2026-12-22 the default was "economy:2" (Opus 5.5 against the forecaster).
SHADOW_FORECASTS = _env("SHADOW_FORECASTS", "candidate:2")
# Experiments that run in parallel with the challenger as shadow forecasts
# (see experiment.py). Comma-separated variant names; "none" turns them off.
SHADOW_EXPERIMENTS = _env("SHADOW_EXPERIMENTS", "resolution_source,market_anchor")
# Shadows stop by themselves at the start of this UTC date. The default is the
# last credit renewal before the prepaid API balance expires (2027-03-01).
SHADOWS_UNTIL = _env("SHADOWS_UNTIL", "2027-02-27")

# Where a run writes its records before the workflow pushes them to the bot-data branch.
DATA_DIR = _env("BOT_DATA_DIR", ".bot_data")


def shadows_active(today: date | None = None) -> bool:
    today = today or datetime.now(timezone.utc).date()
    try:
        return today < date.fromisoformat(SHADOWS_UNTIL)
    except ValueError:
        return False


def shadow_experiments() -> list[str]:
    return [name.strip() for name in SHADOW_EXPERIMENTS.split(",") if name.strip() and name.strip() != "none"]


def shadow_counts() -> dict[str, int]:
    counts: dict[str, int] = {}
    for part in SHADOW_FORECASTS.split(","):
        kind, _, number = part.strip().partition(":")
        if kind in ("candidate", "economy", "helper", "forecaster_medium") and number.isdigit():
            counts[kind] = int(number)
    return counts
