"""
Budget guard for the bot.

The bot runs on a monthly Claude API credit that renews on a fixed day of the
month. This module keeps a small ledger of what the bot has spent in the
current credit cycle and picks a model tier from it, so the bot gets cheaper as
the credit runs down and stops before it would spend real money.

The ledger is a JSON file in `.budget/`. On GitHub Actions the workflow restores
and saves that folder through the Actions cache, because each run starts on a
fresh machine. The ledger only counts what this bot spends; other use of the
same API organization is not visible to it.

The tier follows the pace of spending, not a fixed share of the budget: the bot
stays on the full tier for as long as the credit that is left covers the main
tournament at full cost until the credit renews. If it does not, it steps down
to the first cheaper tier that does. MiniBench comes second: its questions are
forecast only with credit the main tournament is not expected to need.

Settings (environment variables, all optional):
    BUDGET_USD               credit per cycle in USD (default 190: $200 of credit less a margin)
    BUDGET_CYCLE_DAY         day of month the credit renews, in UTC (default 24; the Console shows the
                             grant dated the 24th, checked 2027-01-02. It was 27 until then.)
    BUDGET_PER_RUN_USD       hard cap for one run, in the tracker's dollars (default 40, about 22 billed)
    MAIN_QUESTIONS_PER_DAY   questions the main tournament is expected to open per day (default 4.5)
    COST_FULL_USD            expected cost of one question on the full tier (default 0.65)
    COST_ECONOMY_USD         same, economy tier (default 0.45)
    COST_MINIMAL_USD         same, minimal tier (default 0.30)
    COST_ESTIMATE_FACTOR     billed cost divided by the cost the run-time tracker reports (default 0.55)
    MINIBENCH_USD_PER_DAY    credit MiniBench is expected to need per day, averaged (default 2.4)
    PREPAID_EXTRA_USD        added to the budget until PREPAID_UNTIL, to use up a prepaid balance (default 60)
    PREPAID_UNTIL            UTC date from which the extra no longer applies (default 2027-02-24)

Shadow forecasts come third, after the main tournament and MiniBench: they run
only while the remaining credit exceeds what those two are expected to need.

The prepaid extra: the owner's prepaid API balance (82 USD) expires on
2027-03-01 and is drawn only after a cycle's 200 USD free credit is used up.
A budget of 190 + 60 = 250 ledger dollars is about 227 billed dollars at the
measured factor, so each cycle that uses its whole budget takes about 27 USD
from the prepaid balance. Auto-reload is off, so no new money can be charged.

The run-time cost tracker over-reports. Measured against the Claude Console on
2026-12-05, the billed cost was 0.50 of what the tracker reported, over both
the last 30 days and the current credit cycle. The ledger therefore stores the
tracker's figure times COST_ESTIMATE_FACTOR (0.55, a little above the measured
0.50 as a margin), and every amount in this module is in billed dollars unless
it says otherwise. Re-measure the factor when models or the library change.
"""

from __future__ import annotations

import json
import logging
import os
from dataclasses import dataclass
from datetime import date, datetime, time, timezone
from pathlib import Path

import bot_config

logger = logging.getLogger(__name__)

LEDGER_PATH = Path(".budget") / "ledger.json"

@dataclass(frozen=True)
class Tier:
    name: str
    forecaster_model: str | None
    predictions_per_report: int


TIERS = {
    "full": Tier("full", bot_config.FORECASTER_MODEL, 3),
    "economy": Tier("economy", bot_config.ECONOMY_MODEL, 3),
    "minimal": Tier("minimal", bot_config.HELPER_MODEL, 1),
    "stop": Tier("stop", None, 0),
}


def _env_float(name: str, default: float) -> float:
    raw = os.getenv(name, "").strip()
    try:
        return float(raw) if raw else default
    except ValueError:
        logger.warning(f"{name}={raw!r} is not a number; using {default}")
        return default


def estimate_factor() -> float:
    return _env_float("COST_ESTIMATE_FACTOR", 0.55)


def billed(tracker_usd: float) -> float:
    """Convert a cost reported by the run-time tracker into expected billed dollars."""
    return max(0.0, tracker_usd) * estimate_factor()


def prepaid_extra_usd(today: date | None = None) -> float:
    today = today or datetime.now(timezone.utc).date()
    try:
        until = date.fromisoformat(os.getenv("PREPAID_UNTIL", "").strip() or "2027-02-24")
    except ValueError:
        return 0.0
    return _env_float("PREPAID_EXTRA_USD", 60.0) if today < until else 0.0


def budget_usd(today: date | None = None) -> float:
    return _env_float("BUDGET_USD", 190.0) + prepaid_extra_usd(today)


def per_run_cap_usd() -> float:
    return _env_float("BUDGET_PER_RUN_USD", 40.0)


def cycle_day() -> int:
    return max(1, min(28, int(_env_float("BUDGET_CYCLE_DAY", 24))))


def cycle_start(today: date | None = None) -> date:
    """First day (UTC) of the credit cycle that contains `today`."""
    today = today or datetime.now(timezone.utc).date()
    day = cycle_day()
    if today.day >= day:
        return today.replace(day=day)
    year, month = (today.year, today.month - 1) if today.month > 1 else (today.year - 1, 12)
    return date(year, month, day)


def load_spent(today: date | None = None) -> float:
    """USD the bot has spent in the current cycle. A ledger from an older cycle counts as zero."""
    start = cycle_start(today).isoformat()
    try:
        data = json.loads(LEDGER_PATH.read_text())
    except FileNotFoundError:
        return 0.0
    except (OSError, ValueError) as error:
        logger.warning(f"Could not read budget ledger ({error}); treating spend as 0")
        return 0.0
    if data.get("cycle_start") != start:
        # A ledger whose cycle began inside the current cycle still counts. This
        # happens once, when the renewal day setting is moved to an earlier day.
        try:
            ledger_start = date.fromisoformat(str(data.get("cycle_start")))
        except ValueError:
            return 0.0
        if not (cycle_start(today) < ledger_start < next_cycle_start(today)):
            return 0.0
    spent = float(data.get("spent_usd", 0.0))
    # Ledgers written before 2026-12-05 hold the tracker's uncorrected figure.
    return spent if data.get("unit") == "billed" else billed(spent)


def record_spend(tracker_usd: float, today: date | None = None) -> float:
    """Add a run's cost, as the run-time tracker reported it, to the ledger. Returns the new billed total."""
    start = cycle_start(today).isoformat()
    total = load_spent(today) + billed(tracker_usd)
    LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    LEDGER_PATH.write_text(
        json.dumps(
            {
                "cycle_start": start,
                "spent_usd": round(total, 4),
                "unit": "billed",
                "updated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            },
            indent=2,
        )
    )
    return total


def next_cycle_start(today: date | None = None) -> date:
    start = cycle_start(today)
    year, month = (start.year, start.month + 1) if start.month < 12 else (start.year + 1, 1)
    return date(year, month, start.day)


def days_left_in_cycle(now: datetime | None = None) -> float:
    now = now or datetime.now(timezone.utc)
    renewal = datetime.combine(next_cycle_start(now.date()), time(0), tzinfo=timezone.utc)
    return max(0.0, (renewal - now).total_seconds() / 86400)


def cost_per_question_usd(tier_name: str) -> float:
    defaults = {"full": 0.65, "economy": 0.45, "minimal": 0.30}
    return _env_float(f"COST_{tier_name.upper()}_USD", defaults[tier_name])


def main_reserve_usd(tier_name: str, now: datetime | None = None) -> float:
    """Credit the main tournament is expected to need on this tier until the credit renews."""
    per_day = _env_float("MAIN_QUESTIONS_PER_DAY", 4.5)
    return days_left_in_cycle(now) * per_day * cost_per_question_usd(tier_name)


def pick_tier(spent_usd: float, now: datetime | None = None) -> Tier:
    """The best tier the remaining credit can keep up for the main tournament until renewal."""
    remaining = budget_usd() - spent_usd
    if remaining <= 0:
        return TIERS["stop"]
    for name in ("full", "economy"):
        if remaining >= main_reserve_usd(name, now):
            return TIERS[name]
    return TIERS["minimal"]


def shadows_affordable(spent_usd: float, now: datetime | None = None) -> bool:
    """True while the remaining credit exceeds what the main tournament and MiniBench are expected to need."""
    minibench_reserve = days_left_in_cycle(now) * _env_float("MINIBENCH_USD_PER_DAY", 2.4)
    return budget_usd() - spent_usd > main_reserve_usd("full", now) + minibench_reserve


def minibench_question_allowance(spent_usd: float, now: datetime | None = None) -> int:
    """How many MiniBench questions can be forecast with credit the main tournament will not need."""
    spare = budget_usd() - spent_usd - main_reserve_usd("full", now)
    return max(0, int(spare // cost_per_question_usd("full")))


def run_cap_usd(spent_usd: float) -> float:
    """Most this run may spend, in the run-time tracker's dollars: the per-run cap, or what is left of the cycle budget if that is less."""
    remaining = max(0.0, budget_usd() - spent_usd)
    return max(0.01, min(per_run_cap_usd(), remaining / estimate_factor()))
