# Slot scores

Scored 2026-12-24T01:43:41+00:00. Questions logged: 288; resolved and scored: 96; annulled: 0; not resolved yet: 192.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 96 | 28.59 |
| control_1 | 96 | 27.88 |
| control_2 | 96 | 29.54 |
| lineup_1_forecaster_2_economy | 27 | 36.08 |
| lineup_submitted | 96 | 28.69 |
| shadow_economy_1 | 27 | 35.26 |
| shadow_economy_2 | 27 | 34.27 |
| shadow_forecaster_medium_1 | 14 | 48.15 |
| shadow_helper_1 | 14 | 46.55 |
| shadow_x_market_anchor | 3 | 50.27 |
| shadow_x_resolution_source | 13 | 26.74 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 15 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 15 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 55 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 134 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 88 | 0.04 | 1.45 | provisional, 88 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 88 | -1.73 | 1.63 | provisional, 88 of 100 questions: no detectable difference |
| economy model vs controls | 19 | -0.19 | 4.69 | provisional, 19 of 100 questions: no detectable difference |
| helper model vs controls | 6 | -1.32 | 13.14 | provisional, 6 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 6 | 6.54 | 9.49 | provisional, 6 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 19 | -0.27 | 3.69 | provisional, 19 of 100 questions: no detectable difference |
| resolution source check vs controls | 13 | 4.51 | 2.91 | provisional, 13 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 3 | 4.18 | 3.55 | provisional, 3 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 96 | -0.12 | 1.34 | provisional, 96 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 96 | -1.66 | 1.5 | provisional, 96 of 100 questions: no detectable difference |
| economy model vs controls | 27 | 3.42 | 5.75 | provisional, 27 of 100 questions: no detectable difference |
| helper model vs controls | 14 | 6.72 | 10.76 | provisional, 14 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 14 | 8.32 | 10.18 | provisional, 14 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 27 | 3.59 | 5.38 | provisional, 27 of 100 questions: no detectable difference |
| resolution source check vs controls | 13 | 4.51 | 2.91 | provisional, 13 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 3 | 4.18 | 3.55 | provisional, 3 of 100 questions: no detectable difference |
