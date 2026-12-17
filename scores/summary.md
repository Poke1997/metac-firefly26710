# Slot scores

Scored 2026-12-17T01:59:54+00:00. Questions logged: 255; resolved and scored: 80; annulled: 0; not resolved yet: 175.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 80 | 28.14 |
| control_1 | 80 | 28.28 |
| control_2 | 80 | 29.88 |
| lineup_1_forecaster_2_economy | 15 | 31.74 |
| lineup_submitted | 80 | 28.79 |
| shadow_economy_1 | 15 | 31.3 |
| shadow_economy_2 | 15 | 29.19 |
| shadow_forecaster_medium_1 | 11 | 47.37 |
| shadow_helper_1 | 11 | 45.28 |
| shadow_x_resolution_source | 4 | 3.92 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 72 | -0.82 | 1.65 | provisional, 72 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 72 | -1.68 | 1.92 | provisional, 72 of 100 questions: no detectable difference |
| economy model vs controls | 7 | -6.08 | 9.17 | provisional, 7 of 100 questions: no detectable difference |
| helper model vs controls | 3 | 0.06 | 29.09 | provisional, 3 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 3 | 16.0 | 18.91 | provisional, 3 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 7 | -6.93 | 5.36 | provisional, 7 of 100 questions: no detectable difference |
| resolution source check vs controls | 4 | 2.77 | 7.29 | provisional, 4 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 80 | -0.93 | 1.5 | provisional, 80 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 80 | -1.6 | 1.74 | provisional, 80 of 100 questions: no detectable difference |
| economy model vs controls | 15 | 3.55 | 9.66 | provisional, 15 of 100 questions: no detectable difference |
| helper model vs controls | 11 | 9.29 | 13.7 | provisional, 11 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 11 | 11.39 | 12.92 | provisional, 11 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 15 | 3.58 | 9.09 | provisional, 15 of 100 questions: no detectable difference |
| resolution source check vs controls | 4 | 2.77 | 7.29 | provisional, 4 of 100 questions: no detectable difference |
