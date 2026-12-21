# Slot scores

Scored 2026-12-21T00:39:42+00:00. Questions logged: 271; resolved and scored: 86; annulled: 0; not resolved yet: 185.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 86 | 30.65 |
| control_1 | 86 | 30.46 |
| control_2 | 86 | 31.99 |
| lineup_1_forecaster_2_economy | 21 | 38.55 |
| lineup_submitted | 86 | 30.99 |
| shadow_economy_1 | 21 | 38.63 |
| shadow_economy_2 | 21 | 35.82 |
| shadow_forecaster_medium_1 | 13 | 47.96 |
| shadow_helper_1 | 13 | 45.44 |
| shadow_x_market_anchor | 1 | 85.73 |
| shadow_x_resolution_source | 8 | 35.55 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 78 | -0.44 | 1.55 | provisional, 78 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 78 | -1.61 | 1.78 | provisional, 78 of 100 questions: no detectable difference |
| economy model vs controls | 13 | -5.67 | 5.0 | provisional, 13 of 100 questions: no detectable difference |
| helper model vs controls | 5 | -2.36 | 16.04 | provisional, 5 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 5 | 9.14 | 11.18 | provisional, 5 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 13 | -5.94 | 2.99 | provisional, 13 of 100 questions: no detectable difference |
| resolution source check vs controls | 8 | 3.14 | 3.54 | provisional, 8 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 1 | 10.57 | - | too early (1 question) |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 86 | -0.58 | 1.42 | provisional, 86 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 86 | -1.54 | 1.62 | provisional, 86 of 100 questions: no detectable difference |
| economy model vs controls | 21 | 1.05 | 6.95 | provisional, 21 of 100 questions: no detectable difference |
| helper model vs controls | 13 | 6.94 | 11.62 | provisional, 13 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 13 | 9.46 | 10.93 | provisional, 13 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 21 | 1.19 | 6.52 | provisional, 21 of 100 questions: no detectable difference |
| resolution source check vs controls | 8 | 3.14 | 3.54 | provisional, 8 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 1 | 10.57 | - | too early (1 question) |
