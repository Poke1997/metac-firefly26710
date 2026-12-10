# Slot scores

Scored 2026-12-10T09:55:37+00:00. Questions logged: 173; resolved and scored: 6; annulled: 0; not resolved yet: 167.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 6 | 46.75 |
| control_1 | 6 | 39.59 |
| control_2 | 6 | 48.4 |
| lineup_1_forecaster_2_economy | 4 | 72.71 |
| lineup_submitted | 6 | 48.68 |
| shadow_economy_1 | 4 | 75.95 |
| shadow_economy_2 | 4 | 72.71 |
| shadow_forecaster_medium_1 | 4 | 76.96 |
| shadow_helper_1 | 4 | 79.71 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 3 | 9.81 | 9.15 | provisional, 3 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 3 | -17.84 | 19.19 | provisional, 3 of 100 questions: no detectable difference |
| economy model vs controls | 1 | 39.14 | - | too early (1 question) |
| helper model vs controls | 1 | 57.47 | - | too early (1 question) |
| forecaster at medium effort vs controls | 1 | 51.66 | - | too early (1 question) |
| 1 forecaster + 2 economy vs submitted line-up | 1 | 4.58 | - | too early (1 question) |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 6 | 2.76 | 5.28 | provisional, 6 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 6 | -8.81 | 9.49 | provisional, 6 of 100 questions: no detectable difference |
| economy model vs controls | 4 | 39.66 | 30.16 | provisional, 4 of 100 questions: no detectable difference |
| helper model vs controls | 4 | 45.05 | 30.05 | provisional, 4 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 4 | 42.3 | 30.53 | provisional, 4 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 4 | 31.33 | 31.46 | provisional, 4 of 100 questions: no detectable difference |
