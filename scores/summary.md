# Slot scores

Scored 2026-12-07T02:47:45+00:00. Questions logged: 161; resolved and scored: 4; annulled: 0; not resolved yet: 157.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 4 | 25.72 |
| control_1 | 4 | 14.08 |
| control_2 | 4 | 27.97 |
| lineup_1_forecaster_2_economy | 3 | 48.96 |
| lineup_submitted | 4 | 27.74 |
| shadow_economy_1 | 3 | 53.27 |
| shadow_economy_2 | 3 | 48.96 |
| shadow_forecaster_medium_1 | 3 | 55.83 |
| shadow_helper_1 | 3 | 58.29 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 2 | 14.05 | 14.05 | provisional, 2 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 2 | -28.09 | 28.09 | provisional, 2 of 100 questions: no detectable difference |
| economy model vs controls | 1 | 39.14 | - | too early (1 question) |
| helper model vs controls | 1 | 57.47 | - | too early (1 question) |
| forecaster at medium effort vs controls | 1 | 51.66 | - | too early (1 question) |
| 1 forecaster + 2 economy vs submitted line-up | 1 | 4.58 | - | too early (1 question) |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 4 | 4.7 | 8.06 | provisional, 4 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 4 | -13.89 | 14.11 | provisional, 4 of 100 questions: no detectable difference |
| economy model vs controls | 3 | 52.88 | 38.33 | provisional, 3 of 100 questions: no detectable difference |
| helper model vs controls | 3 | 60.06 | 36.81 | provisional, 3 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 3 | 57.59 | 37.36 | provisional, 3 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 3 | 41.78 | 41.97 | provisional, 3 of 100 questions: no detectable difference |
