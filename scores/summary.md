# Slot scores

Scored 2026-12-22T02:54:31+00:00. Questions logged: 276; resolved and scored: 92; annulled: 0; not resolved yet: 184.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 92 | 29.02 |
| control_1 | 92 | 28.64 |
| control_2 | 92 | 30.46 |
| lineup_1_forecaster_2_economy | 25 | 32.54 |
| lineup_submitted | 92 | 29.33 |
| shadow_economy_1 | 25 | 32.41 |
| shadow_economy_2 | 25 | 30.53 |
| shadow_forecaster_medium_1 | 13 | 47.96 |
| shadow_helper_1 | 13 | 45.44 |
| shadow_x_market_anchor | 3 | 50.27 |
| shadow_x_resolution_source | 12 | 20.87 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 3 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 3 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 55 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 122 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 84 | -0.4 | 1.49 | provisional, 84 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 84 | -1.91 | 1.67 | provisional, 84 of 100 questions: no detectable difference |
| economy model vs controls | 17 | -0.04 | 5.26 | provisional, 17 of 100 questions: no detectable difference |
| helper model vs controls | 5 | -2.36 | 16.04 | provisional, 5 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 5 | 9.14 | 11.18 | provisional, 5 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 17 | -0.22 | 4.13 | provisional, 17 of 100 questions: no detectable difference |
| resolution source check vs controls | 12 | 4.95 | 3.13 | provisional, 12 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 3 | 4.18 | 3.55 | provisional, 3 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 92 | -0.53 | 1.37 | provisional, 92 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 92 | -1.82 | 1.53 | provisional, 92 of 100 questions: no detectable difference |
| economy model vs controls | 25 | 3.81 | 6.22 | provisional, 25 of 100 questions: no detectable difference |
| helper model vs controls | 13 | 6.94 | 11.62 | provisional, 13 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 13 | 9.46 | 10.93 | provisional, 13 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 25 | 3.94 | 5.81 | provisional, 25 of 100 questions: no detectable difference |
| resolution source check vs controls | 12 | 4.95 | 3.13 | provisional, 12 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 3 | 4.18 | 3.55 | provisional, 3 of 100 questions: no detectable difference |
