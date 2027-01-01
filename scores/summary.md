# Slot scores

Scored 2027-01-01T02:09:51+00:00. Questions logged: 362; resolved and scored: 192; annulled: 0; not resolved yet: 170.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 192 | 24.21 |
| control_1 | 192 | 24.15 |
| control_2 | 192 | 25.84 |
| lineup_1_forecaster_2_candidate | 9 | 30.65 |
| lineup_1_forecaster_2_economy | 110 | 25.71 |
| lineup_submitted | 192 | 25.31 |
| shadow_candidate_1 | 9 | 42.8 |
| shadow_candidate_2 | 9 | 25.9 |
| shadow_economy_1 | 110 | 26.36 |
| shadow_economy_2 | 110 | 25.4 |
| shadow_forecaster_medium_1 | 22 | 50.22 |
| shadow_helper_1 | 22 | 58.23 |
| shadow_x_market_anchor | 43 | 25.77 |
| shadow_x_resolution_source | 97 | 17.5 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 89 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 89 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 93 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 208 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 176 | -0.79 | 1.34 | no detectable difference |
| control_1 vs control_2 (noise check) | 176 | -1.69 | 1.32 | no detectable difference |
| candidate model vs controls | 9 | 8.45 | 6.56 | provisional, 9 of 100 questions: no detectable difference |
| 1 forecaster + 2 candidate vs submitted line-up | 9 | 3.07 | 1.23 | provisional, 9 of 100 questions: better |
| economy model vs controls | 94 | 1.21 | 2.44 | provisional, 94 of 100 questions: no detectable difference |
| helper model vs controls | 6 | -1.32 | 13.14 | provisional, 6 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 6 | 6.54 | 9.49 | provisional, 6 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 94 | 0.4 | 2.74 | provisional, 94 of 100 questions: no detectable difference |
| resolution source check vs controls | 97 | -0.15 | 2.29 | provisional, 97 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 43 | -7.21 | 4.28 | provisional, 43 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 192 | -0.78 | 1.24 | no detectable difference |
| control_1 vs control_2 (noise check) | 192 | -1.69 | 1.22 | no detectable difference |
| candidate model vs controls | 9 | 8.45 | 6.56 | provisional, 9 of 100 questions: no detectable difference |
| 1 forecaster + 2 candidate vs submitted line-up | 9 | 3.07 | 1.23 | provisional, 9 of 100 questions: better |
| economy model vs controls | 110 | 2.03 | 2.74 | no detectable difference |
| helper model vs controls | 22 | 6.21 | 9.36 | provisional, 22 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 22 | -1.81 | 9.58 | provisional, 22 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 110 | 1.15 | 2.98 | no detectable difference |
| resolution source check vs controls | 97 | -0.15 | 2.29 | provisional, 97 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 43 | -7.21 | 4.28 | provisional, 43 of 100 questions: no detectable difference |
