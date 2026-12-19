# Slot scores

Scored 2026-12-19T00:49:52+00:00. Questions logged: 265; resolved and scored: 84; annulled: 0; not resolved yet: 181.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 84 | 29.74 |
| control_1 | 84 | 29.53 |
| control_2 | 84 | 31.08 |
| lineup_1_forecaster_2_economy | 19 | 35.59 |
| lineup_submitted | 84 | 30.07 |
| shadow_economy_1 | 19 | 35.67 |
| shadow_economy_2 | 19 | 33.03 |
| shadow_forecaster_medium_1 | 12 | 45.28 |
| shadow_helper_1 | 12 | 42.69 |
| shadow_x_market_anchor | 1 | 85.73 |
| shadow_x_resolution_source | 7 | 31.97 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 76 | -0.43 | 1.59 | provisional, 76 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 76 | -1.62 | 1.83 | provisional, 76 of 100 questions: no detectable difference |
| economy model vs controls | 11 | -5.75 | 5.89 | provisional, 11 of 100 questions: no detectable difference |
| helper model vs controls | 4 | -2.35 | 20.71 | provisional, 4 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 4 | 11.62 | 14.07 | provisional, 4 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 11 | -6.47 | 3.46 | provisional, 11 of 100 questions: no detectable difference |
| resolution source check vs controls | 7 | 3.33 | 4.08 | provisional, 7 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 1 | 10.57 | - | too early (1 question) |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 84 | -0.57 | 1.45 | provisional, 84 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 84 | -1.55 | 1.66 | provisional, 84 of 100 questions: no detectable difference |
| economy model vs controls | 19 | 1.72 | 7.67 | provisional, 19 of 100 questions: no detectable difference |
| helper model vs controls | 12 | 7.72 | 12.61 | provisional, 12 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 12 | 10.31 | 11.85 | provisional, 12 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 19 | 1.64 | 7.2 | provisional, 19 of 100 questions: no detectable difference |
| resolution source check vs controls | 7 | 3.33 | 4.08 | provisional, 7 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 1 | 10.57 | - | too early (1 question) |
