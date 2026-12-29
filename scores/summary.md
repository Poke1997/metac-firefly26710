# Slot scores

Scored 2026-12-29T03:56:14+00:00. Questions logged: 344; resolved and scored: 164; annulled: 0; not resolved yet: 180.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 164 | 23.58 |
| control_1 | 164 | 23.14 |
| control_2 | 164 | 25.1 |
| lineup_1_forecaster_2_candidate | 1 | -12.03 |
| lineup_1_forecaster_2_economy | 93 | 22.99 |
| lineup_submitted | 164 | 24.45 |
| shadow_candidate_1 | 1 | 0.0 |
| shadow_candidate_2 | 1 | -12.03 |
| shadow_economy_1 | 93 | 23.51 |
| shadow_economy_2 | 93 | 22.71 |
| shadow_forecaster_medium_1 | 15 | 49.57 |
| shadow_helper_1 | 15 | 47.43 |
| shadow_x_market_anchor | 33 | 30.39 |
| shadow_x_resolution_source | 79 | 19.59 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 71 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 71 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 86 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 190 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 155 | -0.52 | 1.47 | no detectable difference |
| control_1 vs control_2 (noise check) | 155 | -2.02 | 1.44 | no detectable difference |
| candidate model vs controls | 1 | 10.81 | - | too early (1 question) |
| 1 forecaster + 2 candidate vs submitted line-up | 1 | 3.17 | - | too early (1 question) |
| economy model vs controls | 84 | -1.25 | 1.89 | provisional, 84 of 100 questions: no detectable difference |
| helper model vs controls | 6 | -1.32 | 13.14 | provisional, 6 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 6 | 6.54 | 9.49 | provisional, 6 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 84 | -2.41 | 2.29 | provisional, 84 of 100 questions: no detectable difference |
| resolution source check vs controls | 79 | 0.42 | 2.7 | provisional, 79 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 33 | -5.66 | 4.56 | provisional, 33 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 164 | -0.54 | 1.39 | no detectable difference |
| control_1 vs control_2 (noise check) | 164 | -1.97 | 1.37 | no detectable difference |
| candidate model vs controls | 1 | 10.81 | - | too early (1 question) |
| 1 forecaster + 2 candidate vs submitted line-up | 1 | 3.17 | - | too early (1 question) |
| economy model vs controls | 93 | -0.1 | 2.19 | provisional, 93 of 100 questions: no detectable difference |
| helper model vs controls | 15 | 5.63 | 10.08 | provisional, 15 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 15 | 7.77 | 9.5 | provisional, 15 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 93 | -1.12 | 2.49 | provisional, 93 of 100 questions: no detectable difference |
| resolution source check vs controls | 79 | 0.42 | 2.7 | provisional, 79 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 33 | -5.66 | 4.56 | provisional, 33 of 100 questions: no detectable difference |
