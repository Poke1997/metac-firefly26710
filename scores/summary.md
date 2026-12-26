# Slot scores

Scored 2026-12-26T01:29:01+00:00. Questions logged: 299; resolved and scored: 102; annulled: 0; not resolved yet: 197.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 102 | 28.05 |
| control_1 | 102 | 26.58 |
| control_2 | 102 | 28.26 |
| lineup_1_forecaster_2_economy | 33 | 31.59 |
| lineup_submitted | 102 | 27.48 |
| shadow_economy_1 | 33 | 32.71 |
| shadow_economy_2 | 33 | 29.22 |
| shadow_forecaster_medium_1 | 14 | 48.15 |
| shadow_helper_1 | 14 | 46.55 |
| shadow_x_market_anchor | 6 | 39.6 |
| shadow_x_resolution_source | 19 | 20.9 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 26 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 26 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 59 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 145 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 94 | 0.85 | 1.54 | provisional, 94 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 94 | -1.75 | 1.53 | provisional, 94 of 100 questions: no detectable difference |
| economy model vs controls | 25 | 1.55 | 4.18 | provisional, 25 of 100 questions: no detectable difference |
| helper model vs controls | 6 | -1.32 | 13.14 | provisional, 6 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 6 | 6.54 | 9.49 | provisional, 6 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 25 | 0.59 | 3.09 | provisional, 25 of 100 questions: no detectable difference |
| resolution source check vs controls | 19 | 3.56 | 2.54 | provisional, 19 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 6 | 1.79 | 2.23 | provisional, 6 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 102 | 0.63 | 1.42 | no detectable difference |
| control_1 vs control_2 (noise check) | 102 | -1.68 | 1.42 | no detectable difference |
| economy model vs controls | 33 | 4.08 | 4.96 | provisional, 33 of 100 questions: no detectable difference |
| helper model vs controls | 14 | 6.72 | 10.76 | provisional, 14 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 14 | 8.32 | 10.18 | provisional, 14 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 33 | 3.54 | 4.5 | provisional, 33 of 100 questions: no detectable difference |
| resolution source check vs controls | 19 | 3.56 | 2.54 | provisional, 19 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 6 | 1.79 | 2.23 | provisional, 6 of 100 questions: no detectable difference |
