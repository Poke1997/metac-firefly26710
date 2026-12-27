# Slot scores

Scored 2026-12-27T01:07:16+00:00. Questions logged: 301; resolved and scored: 143; annulled: 0; not resolved yet: 158.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 143 | 27.09 |
| control_1 | 143 | 26.1 |
| control_2 | 143 | 27.86 |
| lineup_1_forecaster_2_economy | 74 | 25.7 |
| lineup_submitted | 143 | 27.36 |
| shadow_economy_1 | 74 | 26.77 |
| shadow_economy_2 | 74 | 25.7 |
| shadow_forecaster_medium_1 | 14 | 48.15 |
| shadow_helper_1 | 14 | 46.55 |
| shadow_x_market_anchor | 28 | 28.07 |
| shadow_x_resolution_source | 60 | 24.88 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 28 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 28 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 61 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 147 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 135 | 0.23 | 1.28 | no detectable difference |
| control_1 vs control_2 (noise check) | 135 | -1.81 | 1.6 | no detectable difference |
| economy model vs controls | 66 | -1.55 | 2.11 | provisional, 66 of 100 questions: no detectable difference |
| helper model vs controls | 6 | -1.32 | 13.14 | provisional, 6 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 6 | 6.54 | 9.49 | provisional, 6 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 66 | -3.56 | 2.69 | provisional, 66 of 100 questions: no detectable difference |
| resolution source check vs controls | 60 | 1.71 | 1.97 | provisional, 60 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 28 | -7.67 | 5.27 | provisional, 28 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 143 | 0.11 | 1.21 | no detectable difference |
| control_1 vs control_2 (noise check) | 143 | -1.75 | 1.51 | no detectable difference |
| economy model vs controls | 74 | -0.09 | 2.55 | provisional, 74 of 100 questions: no detectable difference |
| helper model vs controls | 14 | 6.72 | 10.76 | provisional, 14 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 14 | 8.32 | 10.18 | provisional, 14 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 74 | -1.8 | 2.97 | provisional, 74 of 100 questions: no detectable difference |
| resolution source check vs controls | 60 | 1.71 | 1.97 | provisional, 60 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 28 | -7.67 | 5.27 | provisional, 28 of 100 questions: no detectable difference |
