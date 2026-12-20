# Slot scores

Scored 2026-12-20T00:06:35+00:00. Questions logged: 267; resolved and scored: 85; annulled: 0; not resolved yet: 182.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 85 | 30.09 |
| control_1 | 85 | 29.85 |
| control_2 | 85 | 31.43 |
| lineup_1_forecaster_2_economy | 20 | 36.36 |
| lineup_submitted | 85 | 30.42 |
| shadow_economy_1 | 20 | 36.48 |
| shadow_economy_2 | 20 | 33.53 |
| shadow_forecaster_medium_1 | 12 | 45.28 |
| shadow_helper_1 | 12 | 42.69 |
| shadow_x_market_anchor | 1 | 85.73 |
| shadow_x_resolution_source | 8 | 35.55 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 77 | -0.41 | 1.57 | provisional, 77 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 77 | -1.65 | 1.81 | provisional, 77 of 100 questions: no detectable difference |
| economy model vs controls | 12 | -6.21 | 5.4 | provisional, 12 of 100 questions: no detectable difference |
| helper model vs controls | 4 | -2.35 | 20.71 | provisional, 4 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 4 | 11.62 | 14.07 | provisional, 4 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 12 | -6.61 | 3.16 | provisional, 12 of 100 questions: worse |
| resolution source check vs controls | 8 | 3.14 | 3.54 | provisional, 8 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 1 | 10.57 | - | too early (1 question) |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 85 | -0.56 | 1.44 | provisional, 85 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 85 | -1.57 | 1.64 | provisional, 85 of 100 questions: no detectable difference |
| economy model vs controls | 20 | 1.06 | 7.31 | provisional, 20 of 100 questions: no detectable difference |
| helper model vs controls | 12 | 7.72 | 12.61 | provisional, 12 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 12 | 10.31 | 11.85 | provisional, 12 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 20 | 1.14 | 6.85 | provisional, 20 of 100 questions: no detectable difference |
| resolution source check vs controls | 8 | 3.14 | 3.54 | provisional, 8 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 1 | 10.57 | - | too early (1 question) |
