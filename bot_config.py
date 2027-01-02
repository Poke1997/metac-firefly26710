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
# "base_rate_first" ran from 2026-11-22 to 2027-01-02 and was dropped: 176 scored
# questions, no detectable difference from the controls (decision D1).
CHALLENGER_VARIANT = _env("CHALLENGER_VARIANT", "template")

# Shadow forecasts are made and logged but never submitted. They exist to
# compare cheaper setups against the forecaster on the same research.
# Format: comma-separated "kind:count"; kinds are candidate, economy, helper, forecaster_medium.
# Until 2026-12-22 the default was "economy:2" (Opus 5.5 against the forecaster).
SHADOW_FORECASTS = _env("SHADOW_FORECASTS", "candidate:2")
# Experiments that run in parallel with the challenger as shadow forecasts
# (see experiment.py). Comma-separated variant names; "none" turns them off.
# "resolution_source" and "market_anchor" ran from 2026-12-05 to 2027-01-02 and
# were switched off: neither beat the controls (decisions D3 and D4).
# "status_check" (decision D14, from 2027-01-02): a separate latest-status search
# for binary and multiple-choice questions.
SHADOW_EXPERIMENTS = _env("SHADOW_EXPERIMENTS", "status_check")

# Main tournaments to forecast on, in order: numeric Metaculus project ids or
# slugs. 33121 = Fall 2026 FutureEval (closes 2027-01-06); the Spring 2027
# FutureEval Bot Tournament (project 33232) starts 2027-01-25.
MAIN_TOURNAMENTS = _env("MAIN_TOURNAMENTS", "33121,spring-futureeval-2027")


def main_tournaments() -> list[int | str]:
    return [
        int(item) if item.strip().isdigit() else item.strip()
        for item in MAIN_TOURNAMENTS.split(",")
        if item.strip()
    ]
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
