# Slot scores

Scored 2026-12-30T02:06:49+00:00. Questions logged: 361; resolved and scored: 172; annulled: 0; not resolved yet: 189.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 172 | 23.73 |
| control_1 | 172 | 23.4 |
| control_2 | 172 | 25.27 |
| lineup_1_forecaster_2_candidate | 3 | 13.41 |
| lineup_1_forecaster_2_economy | 98 | 24.48 |
| lineup_submitted | 172 | 24.51 |
| shadow_candidate_1 | 3 | 17.41 |
| shadow_candidate_2 | 3 | 4.08 |
| shadow_economy_1 | 98 | 24.93 |
| shadow_economy_2 | 98 | 24.11 |
| shadow_forecaster_medium_1 | 15 | 49.57 |
| shadow_helper_1 | 15 | 47.43 |
| shadow_x_market_anchor | 35 | 28.63 |
| shadow_x_resolution_source | 86 | 19.82 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 88 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 88 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 93 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 207 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 163 | -0.59 | 1.4 | no detectable difference |
| control_1 vs control_2 (noise check) | 163 | -1.91 | 1.42 | no detectable difference |
| candidate model vs controls | 3 | 2.58 | 5.15 | provisional, 3 of 100 questions: no detectable difference |
| 1 forecaster + 2 candidate vs submitted line-up | 3 | 5.06 | 2.21 | provisional, 3 of 100 questions: better |
| economy model vs controls | 89 | 0.29 | 2.44 | provisional, 89 of 100 questions: no detectable difference |
| helper model vs controls | 6 | -1.32 | 13.14 | provisional, 6 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 6 | 6.54 | 9.49 | provisional, 6 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 89 | -0.48 | 2.77 | provisional, 89 of 100 questions: no detectable difference |
| resolution source check vs controls | 86 | 0.3 | 2.49 | provisional, 86 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 35 | -5.1 | 4.31 | provisional, 35 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 172 | -0.6 | 1.33 | no detectable difference |
| control_1 vs control_2 (noise check) | 172 | -1.87 | 1.35 | no detectable difference |
| candidate model vs controls | 3 | 2.58 | 5.15 | provisional, 3 of 100 questions: no detectable difference |
| 1 forecaster + 2 candidate vs submitted line-up | 3 | 5.06 | 2.21 | provisional, 3 of 100 questions: better |
| economy model vs controls | 98 | 1.24 | 2.56 | provisional, 98 of 100 questions: no detectable difference |
| helper model vs controls | 15 | 5.63 | 10.08 | provisional, 15 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 15 | 7.77 | 9.5 | provisional, 15 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 98 | 0.56 | 2.83 | provisional, 98 of 100 questions: no detectable difference |
| resolution source check vs controls | 86 | 0.3 | 2.49 | provisional, 86 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 35 | -5.1 | 4.31 | provisional, 35 of 100 questions: no detectable difference |
