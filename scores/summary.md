# Slot scores

Scored 2026-12-28T01:26:58+00:00. Questions logged: 302; resolved and scored: 160; annulled: 0; not resolved yet: 142.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 160 | 22.57 |
| control_1 | 160 | 22.27 |
| control_2 | 160 | 24.24 |
| lineup_1_forecaster_2_economy | 90 | 20.96 |
| lineup_submitted | 160 | 23.54 |
| shadow_economy_1 | 90 | 21.53 |
| shadow_economy_2 | 90 | 20.71 |
| shadow_forecaster_medium_1 | 14 | 48.15 |
| shadow_helper_1 | 14 | 46.55 |
| shadow_x_market_anchor | 32 | 28.54 |
| shadow_x_resolution_source | 76 | 18.07 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 29 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 29 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 62 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 148 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 152 | -0.62 | 1.5 | no detectable difference |
| control_1 vs control_2 (noise check) | 152 | -2.04 | 1.47 | no detectable difference |
| economy model vs controls | 82 | -1.23 | 1.94 | provisional, 82 of 100 questions: no detectable difference |
| helper model vs controls | 6 | -1.32 | 13.14 | provisional, 6 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 6 | 6.54 | 9.49 | provisional, 6 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 82 | -2.45 | 2.35 | provisional, 82 of 100 questions: no detectable difference |
| resolution source check vs controls | 76 | 0.32 | 2.81 | provisional, 76 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 32 | -5.83 | 4.7 | provisional, 32 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 160 | -0.69 | 1.42 | no detectable difference |
| control_1 vs control_2 (noise check) | 160 | -1.98 | 1.4 | no detectable difference |
| economy model vs controls | 90 | -0.06 | 2.27 | provisional, 90 of 100 questions: no detectable difference |
| helper model vs controls | 14 | 6.72 | 10.76 | provisional, 14 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 14 | 8.32 | 10.18 | provisional, 14 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 90 | -1.09 | 2.57 | provisional, 90 of 100 questions: no detectable difference |
| resolution source check vs controls | 76 | 0.32 | 2.81 | provisional, 76 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 32 | -5.83 | 4.7 | provisional, 32 of 100 questions: no detectable difference |
