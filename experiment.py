"""
Forecast slots and prompt variants.

Each question gets a list of slots. A slot is one forecast: which model makes
it, which prompt variant it uses, and whether it is submitted or only logged.

Submitted slots are control, control, challenger. The two controls use the
unchanged template prompt; the challenger uses the variant being tested. The
median of three always lies between the two controls or on one of them, so the
challenger cannot move the submitted forecast outside the controls' range. The
gap between the two controls also shows how much two runs of the same prompt
differ by chance.

Shadow slots are never submitted. Two kinds exist: the template prompt on a
cheaper model (to price a cheaper line-up), and shadow experiments, which test
a further variant on the forecaster model while the challenger slot is busy
with another one. A shadow experiment may add its own research section, made
by one extra research call, to the research its slot sees.
"""

from __future__ import annotations

from dataclasses import dataclass

import bot_config
import budget

# Text that starts the instruction part of every template forecast prompt.
# Everything before it (question, criteria, research) is shared by all slots.
INSTRUCTIONS_MARKER = "Before answering you write:"

BASE_RATE_FIRST_PREFACE = """First, write an OUTSIDE VIEW section before you consider the specifics of the current situation:
- Name the reference class this question belongs to (comparable past events, or how this quantity has behaved over periods of the same length).
- State the base rate or historical distribution for that reference class, using figures from the research where it gives them.
- State the forecast you would make from the outside view alone.

Then write an INSIDE VIEW section using the steps below. For each piece of current evidence, say whether it moves you away from the outside-view forecast, in which direction and by roughly how much. Weak or ambiguous evidence should move you only a little.

"""


RESOLUTION_SOURCE_PREFACE = """The research ends with a RESOLUTION SOURCE CHECK, made by reading the source this question resolves from. Before anything else, restate the latest value or statement it reports and its date, and say how far that is from each outcome or threshold in the question. Treat it as the most reliable evidence about the current state, and let later steps move you from it only for reasons you name.

"""

MARKET_ANCHOR_PREFACE = """The research ends with a QUANTITATIVE ANCHORS section. Build your distribution from it before you use the steps below:
- Centre: the market-implied or consensus figure for the resolution date if one is given, otherwise the latest value adjusted for its recent trend.
- Width: the historical variability over a period as long as the time left. Widen it only for risks you name.
- State the centre and the 10th to 90th percentile range you derive, then check them against the rest of the research.

"""


STATUS_CHECK_PREFACE = """The research ends with a LATEST STATUS CHECK: a separate search for what has happened in the last two weeks and what is scheduled before the question closes. Before anything else:
- Restate the current status it reports, with dates, and say plainly whether the event in question has already happened, is under way, or has a scheduled trigger before the deadline.
- If the check says the current status could not be confirmed, say so, and do not give any outcome less than 5% or more than 95% on the strength of older information alone.
- Where the check and the rest of the research disagree about the current state, go with the more recent dated source and say which one that is.

"""


@dataclass(frozen=True)
class ShadowExperiment:
    variant: str
    preface: str
    research_heading: str  # heading of the extra research section this variant adds
    question_types: tuple[str, ...] | None  # class names it applies to; None = every type


SHADOW_EXPERIMENTS = {
    "resolution_source": ShadowExperiment(
        "resolution_source", RESOLUTION_SOURCE_PREFACE, "RESOLUTION SOURCE CHECK", None
    ),
    "market_anchor": ShadowExperiment(
        "market_anchor", MARKET_ANCHOR_PREFACE, "QUANTITATIVE ANCHORS", ("NumericQuestion", "DiscreteQuestion")
    ),
    # Decision D14 (2027-01-02): the worst misses were binary questions where a low
    # probability was given to something that had already happened or was about to.
    "status_check": ShadowExperiment(
        "status_check", STATUS_CHECK_PREFACE, "LATEST STATUS CHECK", ("BinaryQuestion", "MultipleChoiceQuestion")
    ),
}


@dataclass(frozen=True)
class Slot:
    name: str
    submitted: bool
    llm_key: str  # key into the bot's slot LLMs: forecaster, candidate, economy, helper, forecaster_medium
    variant: str  # template, base_rate_first, or a shadow experiment's name
    extra_research: str | None = None  # shadow experiment whose research section this slot also sees


def build_slots(tier: budget.Tier, shadows_affordable: bool = True) -> list[Slot]:
    if tier.predictions_per_report <= 1:
        return [Slot("control_1", True, "forecaster", "template")]

    slots = [
        Slot("control_1", True, "forecaster", "template"),
        Slot("control_2", True, "forecaster", "template"),
        Slot("challenger", True, "forecaster", bot_config.CHALLENGER_VARIANT),
    ]
    if tier.name == "full" and shadows_affordable and bot_config.shadows_active():
        for kind, count in bot_config.shadow_counts().items():
            for number in range(1, count + 1):
                slots.append(Slot(f"shadow_{kind}_{number}", False, kind, "template"))
        for name in bot_config.shadow_experiments():
            if name in SHADOW_EXPERIMENTS:
                slots.append(Slot(f"shadow_x_{name}", False, "forecaster", name, extra_research=name))
    return slots


def slots_for_question(slots: list[Slot], question_type: str) -> list[Slot]:
    """Drop shadow experiments that do not apply to this type of question."""
    kept = []
    for slot in slots:
        spec = SHADOW_EXPERIMENTS.get(slot.extra_research or "")
        if spec and spec.question_types is not None and question_type not in spec.question_types:
            continue
        kept.append(slot)
    return kept


def split_prompt(prompt: str) -> tuple[str, str]:
    """Split a template forecast prompt into (shared context, instructions)."""
    index = prompt.find(INSTRUCTIONS_MARKER)
    if index <= 0:
        return "", prompt
    return prompt[:index], prompt[index:]


def apply_variant(instructions: str, variant: str) -> str:
    if variant == "base_rate_first":
        return BASE_RATE_FIRST_PREFACE + instructions
    if variant in SHADOW_EXPERIMENTS:
        return SHADOW_EXPERIMENTS[variant].preface + instructions
    return instructions
