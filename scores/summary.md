# Slot scores

Scored 2026-12-12T11:23:32+00:00. Questions logged: 182; resolved and scored: 12; annulled: 0; not resolved yet: 170.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 12 | 40.91 |
| control_1 | 12 | 39.18 |
| control_2 | 12 | 45.44 |
| lineup_1_forecaster_2_economy | 8 | 45.52 |
| lineup_submitted | 12 | 43.85 |
| shadow_economy_1 | 8 | 44.05 |
| shadow_economy_2 | 8 | 45.69 |
| shadow_forecaster_medium_1 | 7 | 49.85 |
| shadow_helper_1 | 7 | 51.45 |
| shadow_x_resolution_source | 1 | 20.35 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 7 | 1.42 | 5.14 | provisional, 7 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 7 | -9.72 | 7.91 | provisional, 7 of 100 questions: no detectable difference |
| economy model vs controls | 3 | 4.04 | 18.25 | provisional, 3 of 100 questions: no detectable difference |
| helper model vs controls | 2 | 18.51 | 38.95 | provisional, 2 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 2 | 19.45 | 32.2 | provisional, 2 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 3 | -6.08 | 8.23 | provisional, 3 of 100 questions: no detectable difference |
| resolution source check vs controls | 1 | 1.29 | - | too early (1 question) |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 12 | -1.4 | 3.12 | provisional, 12 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 12 | -6.26 | 4.74 | provisional, 12 of 100 questions: no detectable difference |
| economy model vs controls | 8 | 13.42 | 17.21 | provisional, 8 of 100 questions: no detectable difference |
| helper model vs controls | 7 | 18.22 | 20.49 | provisional, 7 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 7 | 16.63 | 20.57 | provisional, 7 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 8 | 12.31 | 16.42 | provisional, 8 of 100 questions: no detectable difference |
| resolution source check vs controls | 1 | 1.29 | - | too early (1 question) |
