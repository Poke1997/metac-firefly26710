# Slot scores

Scored 2027-01-02T02:12:07+00:00. Questions logged: 363; resolved and scored: 208; annulled: 0; not resolved yet: 155.
Challenger variant(s) in the data: base_rate_first, template.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 208 | 26.67 |
| control_1 | 208 | 27.01 |
| control_2 | 208 | 28.42 |
| lineup_1_forecaster_2_candidate | 10 | 26.38 |
| lineup_1_forecaster_2_economy | 121 | 28.82 |
| lineup_submitted | 208 | 27.89 |
| shadow_candidate_1 | 10 | 37.31 |
| shadow_candidate_2 | 10 | 22.11 |
| shadow_economy_1 | 121 | 29.0 |
| shadow_economy_2 | 121 | 28.5 |
| shadow_forecaster_medium_1 | 29 | 56.42 |
| shadow_helper_1 | 29 | 61.65 |
| shadow_x_market_anchor | 44 | 24.86 |
| shadow_x_resolution_source | 102 | 18.28 |

## Shadow slots: every logged question, resolved or not

A failure is a forecast that did not come back (an error, or the model refusing the question).

| Slot | Forecasts tried | Failures | Model(s) |
|---|---|---|---|
| shadow_candidate_1 | 90 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_candidate_2 | 90 | 0 (0.0%) | anthropic/claude-opus-5-6 |
| shadow_economy_1 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_economy_2 | 179 | 0 (0.0%) | anthropic/claude-opus-5-5 |
| shadow_forecaster_medium_1 | 60 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_helper_1 | 60 | 0 (0.0%) | anthropic/claude-sonnet-5-5 |
| shadow_x_market_anchor | 93 | 0 (0.0%) | anthropic/claude-fable-5-2 |
| shadow_x_resolution_source | 208 | 0 (0.0%) | anthropic/claude-fable-5-2 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 186 | -1.12 | 1.3 | no detectable difference |
| control_1 vs control_2 (noise check) | 186 | -1.46 | 1.33 | no detectable difference |
| candidate model vs controls | 10 | 8.42 | 5.87 | provisional, 10 of 100 questions: no detectable difference |
| 1 forecaster + 2 candidate vs submitted line-up | 10 | 3.41 | 1.15 | provisional, 10 of 100 questions: better |
| economy model vs controls | 99 | 0.71 | 2.33 | provisional, 99 of 100 questions: no detectable difference |
| helper model vs controls | 7 | -2.36 | 11.15 | provisional, 7 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 7 | 4.06 | 8.4 | provisional, 7 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 99 | 0.64 | 2.65 | provisional, 99 of 100 questions: no detectable difference |
| resolution source check vs controls | 102 | 0.38 | 2.25 | no detectable difference |
| market anchor vs controls (numeric questions) | 44 | -6.32 | 4.27 | provisional, 44 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 208 | -1.05 | 1.17 | no detectable difference |
| control_1 vs control_2 (noise check) | 208 | -1.42 | 1.2 | no detectable difference |
| candidate model vs controls | 10 | 8.42 | 5.87 | provisional, 10 of 100 questions: no detectable difference |
| 1 forecaster + 2 candidate vs submitted line-up | 10 | 3.41 | 1.15 | provisional, 10 of 100 questions: better |
| economy model vs controls | 121 | 1.44 | 2.51 | no detectable difference |
| helper model vs controls | 29 | 3.34 | 7.21 | provisional, 29 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 29 | -1.89 | 7.24 | provisional, 29 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 121 | 1.23 | 2.74 | no detectable difference |
| resolution source check vs controls | 102 | 0.38 | 2.25 | no detectable difference |
| market anchor vs controls (numeric questions) | 44 | -6.32 | 4.27 | provisional, 44 of 100 questions: no detectable difference |
