# Slot scores

Scored 2026-12-21T20:10:07+00:00. Questions logged: 273; resolved and scored: 91; annulled: 0; not resolved yet: 182.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 91 | 28.87 |
| control_1 | 91 | 28.56 |
| control_2 | 91 | 30.31 |
| lineup_1_forecaster_2_economy | 25 | 32.54 |
| lineup_submitted | 91 | 29.19 |
| shadow_economy_1 | 25 | 32.41 |
| shadow_economy_2 | 25 | 30.53 |
| shadow_forecaster_medium_1 | 13 | 47.96 |
| shadow_helper_1 | 13 | 45.44 |
| shadow_x_market_anchor | 3 | 50.27 |
| shadow_x_resolution_source | 12 | 20.87 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 83 | -0.43 | 1.51 | provisional, 83 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 83 | -1.83 | 1.69 | provisional, 83 of 100 questions: no detectable difference |
| economy model vs controls | 17 | -0.04 | 5.26 | provisional, 17 of 100 questions: no detectable difference |
| helper model vs controls | 5 | -2.36 | 16.04 | provisional, 5 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 5 | 9.14 | 11.18 | provisional, 5 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 17 | -0.22 | 4.13 | provisional, 17 of 100 questions: no detectable difference |
| resolution source check vs controls | 12 | 4.95 | 3.13 | provisional, 12 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 3 | 4.18 | 3.55 | provisional, 3 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 91 | -0.56 | 1.39 | provisional, 91 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 91 | -1.75 | 1.55 | provisional, 91 of 100 questions: no detectable difference |
| economy model vs controls | 25 | 3.81 | 6.22 | provisional, 25 of 100 questions: no detectable difference |
| helper model vs controls | 13 | 6.94 | 11.62 | provisional, 13 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 13 | 9.46 | 10.93 | provisional, 13 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 25 | 3.94 | 5.81 | provisional, 25 of 100 questions: no detectable difference |
| resolution source check vs controls | 12 | 4.95 | 3.13 | provisional, 12 of 100 questions: no detectable difference |
| market anchor vs controls (numeric questions) | 3 | 4.18 | 3.55 | provisional, 3 of 100 questions: no detectable difference |
