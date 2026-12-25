# Slot scores

Scored 2026-12-25T01:37:36+00:00. Questions logged: 296; resolved and scored: 101; annulled: 0; not resolved yet: 195.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 101 | 28.14 |
| control_1 | 101 | 26.69 |
| control_2 | 101 | 28.31 |
| lineup_1_forecaster_2_economy | 32 | 32.09 |
| lineup_submitted | 101 | 27.51 |
| shadow_economy_1 | 32 | 33.25 |
| shadow_economy_2 | 32 | 29.65 |
| shadow_forecaster_medium_1 | 14 | 48.15 |
| shadow_helper_1 | 14 | 46.55 |
| shadow_x_market_anchor | 5 | 43.64 |
| shadow_x_resolution_source | 18 | 21.2 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 23 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 23 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 57 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 142 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 93 | 0.86 | 1.55 | provisional, 93 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 93 | -1.68 | 1.55 | provisional, 93 of 100 questions: no detectable difference |
| economy model vs controls | 24 | 1.79 | 4.35 | provisional, 24 of 100 questions: no detectable difference |
| helper model vs controls | 6 | -1.32 | 13.14 | provisional, 6 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 6 | 6.54 | 9.49 | provisional, 6 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 24 | 0.96 | 3.2 | provisional, 24 of 100 questions: no detectable difference |
| resolution source check vs controls | 18 | 3.98 | 2.64 | provisional, 18 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 5 | 2.19 | 2.68 | provisional, 5 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 101 | 0.64 | 1.44 | no detectable difference |
| control_1 vs control_2 (noise check) | 101 | -1.61 | 1.43 | no detectable difference |
| economy model vs controls | 32 | 4.34 | 5.11 | provisional, 32 of 100 questions: no detectable difference |
| helper model vs controls | 14 | 6.72 | 10.76 | provisional, 14 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 14 | 8.32 | 10.18 | provisional, 14 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 32 | 3.91 | 4.62 | provisional, 32 of 100 questions: no detectable difference |
| resolution source check vs controls | 18 | 3.98 | 2.64 | provisional, 18 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 5 | 2.19 | 2.68 | provisional, 5 of 100 questions: no detectable difference |
