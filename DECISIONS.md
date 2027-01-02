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
- Status: done 2027-01-02: dropped (pull request #7 merged 10:33 JST, commit 0d438e4); challenger slot runs the template until a new variant is named | Earlier: open. Readout 2027-01-02: 176 questions, -0.79, SE 1.34, verdict no detectable difference -> rule says drop. Claude recommends drop; it is implemented in pull request #7 and becomes `done` when Poke merges it (see D11).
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
- Status: done 2027-01-02: switched off with pull request #7; closed data set | Earlier: open (running since 2026-12-05). Readout 2027-01-02: 97 of 100 questions, -0.15, SE 2.29. Claude recommends switching it off now; implemented in pull request #7 (see D11).
- Trigger: comparison "resolution source check vs controls" has 100 or more questions (12 on 2026-12-21).
- Rule: verdict "better" -> promote (challenger slot first, or straight into all slots if D1 is settled).
  Anything else -> switch the shadow off to save credit.

## D4. Shadow experiment "market_anchor" (numeric questions only)
- Status: done 2027-01-02: stopped early with pull request #7 on Poke's merge; closed data set | Earlier: open (running since 2026-12-05). Readout 2027-01-02: 43 questions, -7.21, SE 4.28. Claude recommends stopping early (it cannot plausibly reach "better" by 100 questions); this departs from the 100-question rule, so it is Poke's call; implemented in pull request #7 (see D11).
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
- Trigger: first weekly review after the 24th of each month (the credit renews on the 24th).
- Do: Poke asks Claude to compare the bot's ledger with the Claude Console billing page for the cycle that
  just ended (credit used, prepaid balance left). Adjust COST_ESTIMATE_FACTOR if they differ by more than 10%.
- Last done: 2027-01-02. Console: the 2026-11-24 grant was used in full and $8.22 came from prepaid ($73.86 prepaid left, expires 2027-03-01); the 2026-12-24 grant had $120.35 of $200 left. Billed cost was 0.48 to 0.50 of the tracker figure against the 0.55 the bot uses, so the ledger overstates by about 10%: factor kept at 0.55. Finding: the credit is granted on the 24th, not the 27th (fixed in pull request #7).
- Before that: 2026-12-05 (factor measured 0.50, set 0.55).

## D9. Spring 2027 season setup
- Status: done 2027-01-02 except the Fall leaderboard evidence (save once `finalized` is true): pull request #7 merged; first run on it (53231369934) forecast the Spring practice question 47325 with all five slots, cycle start 2026-12-24, budget 250 | Earlier: open. Checked 2027-01-02: the Spring 2027 FutureEval Bot Tournament exists (slug spring-futureeval-2027, project 33232), starts 2027-01-25, ends 2027-05-01, one practice question open. The bot was wired to Fall only; pull request #7 adds Spring (see D11). Still to do after the merge: confirm a Spring forecast in the run records; submit the Metaculus season form for Spring 2027 (D12); save the Fall leaderboard evidence once `finalized` is true.
- Trigger: Metaculus opens the Spring 2027 bot tournament (expected early January 2027; Fall closes 2027-01-06).
- Do: confirm the bot forecasts on the new tournament, update the project id used by track_record and the
  README, save evidence of the Fall leaderboard once `finalized` is true.
- Note: Poke is away 2026-12-31 to 2027-01-17; Claude can do this on request from his phone.

## D10. Closed set: Opus 5.5 against Fable 5.2
- Status: information only, no action
- Data: `shadow_economy_1/2`, 2026-12-05 to 2026-12-22. Read "economy model vs controls" once most of
  those questions have resolved; it is a second opinion for D2, not a decision of its own.

## D11. Merge pull request #7 (Spring 2027, credit day 24, readouts D1/D3/D4)
- Status: done 2027-01-02: merged by Poke 10:33 JST (commit 0d438e4), verified in run 53231369934 | Earlier: open
- Trigger: now. Hard date: before 2027-01-25, when the Spring tournament starts; without it the bot does not forecast Spring questions at all.
- Check: `bot_config.py` on main contains MAIN_TOURNAMENTS once it is merged.
- Who acts: Poke presses "Squash and merge" at https://github.com/Poke1997/metac-firefly26710/pull/7 (or tells Claude which of D1/D3/D4 to take out first).

## D12. Metaculus season form for Spring 2027
- Status: open, in progress 2027-01-02: form opened in Poke's Chrome and factual fields filled (not submitted); waiting for Poke's own words for the free-text answers. Credits have reopened for Spring 2027 but are performance-based: only non-commercial bots in the top 5% of a MiniBench this season or of the previous FutureEval tournament are eligible (resources page, read 2027-01-02); funding is first come, first served, mostly in the first month | Earlier: open
- Trigger: now. The form (https://forms.gle/aQdYMq9Pisrf1v7d8) says on 2027-01-02 that it is required every season and has a "Spring 2027" choice. Its credit question still shows the old "closed for the Fall season" note, so whether free LLM credits have reopened is not known; choosing "Yes (move to next section)" shows it.
- Note: the form asks bot makers not to send AI-initiated emails and asks how automated the bot is. Poke should answer the free-text questions in his own words; Claude can fill the factual fields with him.
- Who acts: Poke, with Claude's help, before 2027-01-25.

## D13. AskNews access for Spring 2027
- Status: waiting for AskNews reply. Sent 2027-01-02: application to metaculus@asknews.app (the address on the resources page; window 2027-01-01 to 2027-01-14, 75 slots, first come first served) and a reply on the November thread with Robert Caulk. If accepted: Poke creates the key and adds the ASKNEWS_API_KEY secret himself; then design an AskNews shadow. Trigger for a reminder: no reply by 2027-01-09 | Earlier: open
- Trigger: now (applications opened 2027-01-01; Fall applications closed when that season started, so apply before 2027-01-25).
- Who acts: Poke says "send the AskNews Spring application" and Claude checks the current method and sends it, or he replies in the Gmail thread himself.
- Then: when the key arrives, AskNews enters as a research experiment (challenger or shadow), not for all forecasts.

## D14. Next experiment for the free challenger slot and the spare credit
- Status: open (approved by Poke 2027-01-02, incl. using the prepaid balance). Built as shadow experiment `status_check` (binary and multiple-choice questions: separate latest-status search + rule against under 5% / over 95% when status is unconfirmed) in pull request #8, waiting for Poke's merge. Trigger for readout: comparison "status check vs controls" reaches 100 scored questions. Rule: adopt into the submitted line-up only if the gain is larger than 2 standard errors; otherwise switch off | Earlier: open (proposal by Claude 2027-01-02, not decided)
- Background: three prompt-level experiments showed no detectable effect, and offline checks on the logged forecasts show no gain from more forecasts per question (5 against 3: -0.89, SE 0.71) and little from 3 against 1 (+1.16, SE 0.95). The worst misses are questions where the research missed the current state of the world. So the next lever to test is research, not prompts.
- Proposal: a shadow with deeper research (the candidate model doing the web research with a larger search budget), then AskNews when the key arrives (D13).
- Trigger: D11 is done.
