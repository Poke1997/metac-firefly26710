# Pending decisions for the bot

This file is the single list of decisions that are waiting for a milestone. Three readers use it:
the weekly review task (it checks every trigger and reminds Poke), Claude in any chat about the bot
(check this file first and say which decisions are due), and Poke.

How to maintain it: when a decision is made, change its Status line to `done YYYY-MM-DD: <what was decided>`
and leave the entry in place. Add new decisions at the end. Never delete an entry.

Where the numbers come from: `scores/summary.json`, comparisons under "tournament and MiniBench only",
unless an entry says otherwise. "Questions" is the `questions` field of that comparison.

General adoption rule (set 2026-11-23): at least 100 scored questions, and a gain above 2 standard errors
(the `verdict` field reads "better"). A cheaper option only has to be not worse (see D2).

---

## D1. Challenger prompt "base_rate_first": adopt or drop
- Status: open
- Trigger: comparison "challenger vs controls" has 100 or more questions (83 on 2026-12-21).
- Rule: verdict "better" -> make it the prompt for all three submitted forecasts. Anything else -> drop it.
- Then: put the best-looking shadow experiment (D3, D4) into the challenger slot, or the next idea in
  ROADMAP_2026-11-23.md (Poke's Mac, folder "01_Metaculus forecasting bot").
- Who acts: Poke says go; Claude changes CHALLENGER_VARIANT by pull request.

## D2. Claude Opus 5.6 as forecaster (half the price of Fable 5.2)
- Status: open (shadow test running since 2026-12-22 06:03 JST, pull request #6 merged)
- Trigger: comparison "candidate model vs controls" has 100 or more questions.
- Rule (not-worse rule, because it is cheaper): switch if the verdict is NOT "worse" AND the failure rate
  of `shadow_candidate_1` and `shadow_candidate_2` in `shadow_slots` is under 3%.
- Step 1 if it passes: submitted line-up becomes 1 Fable + 2 Opus 5.6. Also look at
  "1 forecaster + 2 candidate vs submitted line-up"; it must not read "worse".
- Step 2: after another 100 scored questions on the new line-up, decide on all three Opus 5.6.
- If it fails: keep Fable 5.2; re-test when the next Opus is released.
- Limits of the test: 100 questions cannot detect a difference smaller than about 3 points.
- Who acts: Poke says go; Claude changes the line-up by pull request, with a Test Bot run first.

## D3. Shadow experiment "resolution_source" (read the resolution source directly)
- Status: open (running since 2026-12-05)
- Trigger: comparison "resolution source check vs controls" has 100 or more questions (12 on 2026-12-21).
- Rule: verdict "better" -> promote (challenger slot first, or straight into all slots if D1 is settled).
  Anything else -> switch the shadow off to save credit.

## D4. Shadow experiment "market_anchor" (numeric questions only)
- Status: open (running since 2026-12-05)
- Trigger: comparison "market anchor vs controls (numeric questions)" has 100 or more questions
  (3 on 2026-12-21), or the date reaches 2027-02-20, whichever comes first.
- Rule: at 100 questions, as D3. If the date comes first, decide on the provisional reading and say so.

## D5. Merge pull request #6 (Opus 5.6 shadow test)
- Status: done 2026-12-22: merged by Poke at 06:03 JST (commit 0ef61e5); the Opus 5.6 shadow test collects data from this date
- Trigger: now. Poke leaves for 长沙 on 2026-12-31; merge before then.
- Check: `bot_config.py` on main contains CANDIDATE_MODEL once it is merged.
- Who acts: Poke presses "Squash and merge" at https://github.com/Poke1997/metac-firefly26710/pull/6

## D6. Claude Sonnet 5.6 for research and parsing
- Status: parked 2026-12-22
- Why parked: no clear gain over Sonnet 5.5 in first independent results, higher token use with tools,
  and its safeguards can refuse biology and cyber topics, which would leave those forecasts without research.
- Trigger: D2 is done, OR Anthropic announces a retirement date for Sonnet 5.5, OR `status/models.json`
  lists a model in `in_use_but_not_listed_by_api`.
- Then: test it as a shadow research call on about 10 Test Bot questions before any switch.

## D7. What continues after 2027-02-27
- Status: open
- Trigger: date reaches 2027-02-13 (two weeks before the shadows and the prepaid extra end by themselves).
- Decide: which shadows are worth keeping inside the free credit alone, and the budget from 2027-02-27.

## D8. Cost-factor check after each credit renewal
- Status: recurring
- Trigger: first weekly review after the 27th of each month.
- Do: Poke asks Claude to compare the bot's ledger with the Claude Console billing page for the cycle that
  just ended (credit used, prepaid balance left). Adjust COST_ESTIMATE_FACTOR if they differ by more than 10%.
- Last done: 2026-12-05 (factor measured 0.50, set 0.55).

## D9. Spring 2027 season setup
- Status: open
- Trigger: Metaculus opens the Spring 2027 bot tournament (expected early January 2027; Fall closes 2027-01-06).
- Do: confirm the bot forecasts on the new tournament, update the project id used by track_record and the
  README, save evidence of the Fall leaderboard once `finalized` is true.
- Note: Poke is away 2026-12-31 to 2027-01-17; Claude can do this on request from his phone.

## D10. Closed set: Opus 5.5 against Fable 5.2
- Status: information only, no action
- Data: `shadow_economy_1/2`, 2026-12-05 to 2026-12-22. Read "economy model vs controls" once most of
  those questions have resolved; it is a second opinion for D2, not a decision of its own.
