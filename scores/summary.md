# Slot scores

Scored 2026-12-18T00:56:02+00:00. Questions logged: 257; resolved and scored: 82; annulled: 0; not resolved yet: 175.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 82 | 28.88 |
| control_1 | 82 | 29.13 |
| control_2 | 82 | 30.55 |
| lineup_1_forecaster_2_economy | 17 | 34.07 |
| lineup_submitted | 82 | 29.52 |
| shadow_economy_1 | 17 | 33.69 |
| shadow_economy_2 | 17 | 31.22 |
| shadow_forecaster_medium_1 | 11 | 47.37 |
| shadow_helper_1 | 11 | 45.28 |
| shadow_x_resolution_source | 6 | 24.87 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 74 | -0.85 | 1.61 | provisional, 74 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 74 | -1.48 | 1.88 | provisional, 74 of 100 questions: no detectable difference |
| economy model vs controls | 9 | -7.25 | 7.1 | provisional, 9 of 100 questions: no detectable difference |
| helper model vs controls | 3 | 0.06 | 29.09 | provisional, 3 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 3 | 16.0 | 18.91 | provisional, 3 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 9 | -6.91 | 4.25 | provisional, 9 of 100 questions: no detectable difference |
| resolution source check vs controls | 6 | 3.98 | 4.76 | provisional, 6 of 100 questions: no detectable difference |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 82 | -0.96 | 1.46 | provisional, 82 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 82 | -1.42 | 1.7 | provisional, 82 of 100 questions: no detectable difference |
| economy model vs controls | 17 | 1.8 | 8.59 | provisional, 17 of 100 questions: no detectable difference |
| helper model vs controls | 11 | 9.29 | 13.7 | provisional, 11 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 11 | 11.39 | 12.92 | provisional, 11 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 17 | 2.35 | 8.05 | provisional, 17 of 100 questions: no detectable difference |
| resolution source check vs controls | 6 | 3.98 | 4.76 | provisional, 6 of 100 questions: no detectable difference |
