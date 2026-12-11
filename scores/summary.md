# Slot scores

Scored 2026-12-11T11:07:29+00:00. Questions logged: 178; resolved and scored: 7; annulled: 0; not resolved yet: 171.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 7 | 34.2 |
| control_1 | 7 | 28.06 |
| control_2 | 7 | 37.27 |
| lineup_1_forecaster_2_economy | 5 | 49.95 |
| lineup_submitted | 7 | 35.85 |
| shadow_economy_1 | 5 | 49.27 |
| shadow_economy_2 | 5 | 49.95 |
| shadow_forecaster_medium_1 | 5 | 53.35 |
| shadow_helper_1 | 5 | 52.3 |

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
| challenger vs controls | 7 | 1.54 | 4.63 | provisional, 7 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 7 | -9.21 | 8.03 | provisional, 7 of 100 questions: no detectable difference |
| economy model vs controls | 5 | 28.94 | 25.7 | provisional, 5 of 100 questions: no detectable difference |
| helper model vs controls | 5 | 31.63 | 26.86 | provisional, 5 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 5 | 32.68 | 25.53 | provisional, 5 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 5 | 25.07 | 25.16 | provisional, 5 of 100 questions: no detectable difference |
