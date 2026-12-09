# Slot scores

Scored 2026-12-09T06:02:30+00:00. Questions logged: 167; resolved and scored: 5; annulled: 0; not resolved yet: 162.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 5 | 28.03 |
| control_1 | 5 | 18.72 |
| control_2 | 5 | 29.29 |
| lineup_1_forecaster_2_economy | 3 | 48.96 |
| lineup_submitted | 5 | 29.62 |
| shadow_economy_1 | 3 | 53.27 |
| shadow_economy_2 | 3 | 48.96 |
| shadow_forecaster_medium_1 | 3 | 55.83 |
| shadow_helper_1 | 3 | 58.29 |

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
| challenger vs controls | 5 | 4.03 | 6.28 | provisional, 5 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 5 | -10.57 | 11.42 | provisional, 5 of 100 questions: no detectable difference |
| economy model vs controls | 3 | 52.88 | 38.33 | provisional, 3 of 100 questions: no detectable difference |
| helper model vs controls | 3 | 60.06 | 36.81 | provisional, 3 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 3 | 57.59 | 37.36 | provisional, 3 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 3 | 41.78 | 41.97 | provisional, 3 of 100 questions: no detectable difference |
