# Slot scores

Scored 2026-12-13T09:19:29+00:00. Questions logged: 184; resolved and scored: 14; annulled: 0; not resolved yet: 170.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 14 | 38.13 |
| control_1 | 14 | 36.54 |
| control_2 | 14 | 41.47 |
| lineup_1_forecaster_2_economy | 10 | 40.57 |
| lineup_submitted | 14 | 40.46 |
| shadow_economy_1 | 10 | 40.14 |
| shadow_economy_2 | 10 | 39.77 |
| shadow_forecaster_medium_1 | 8 | 48.63 |
| shadow_helper_1 | 8 | 44.28 |
| shadow_x_resolution_source | 2 | 14.64 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 9 | 1.61 | 3.94 | provisional, 9 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 9 | -6.87 | 6.41 | provisional, 9 of 100 questions: no detectable difference |
| economy model vs controls | 5 | 2.87 | 10.03 | provisional, 5 of 100 questions: no detectable difference |
| helper model vs controls | 3 | 0.06 | 29.09 | provisional, 3 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 3 | 16.0 | 18.91 | provisional, 3 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 5 | -3.39 | 4.96 | provisional, 5 of 100 questions: no detectable difference |
| resolution source check vs controls | 2 | 1.42 | 0.13 | provisional, 2 of 100 questions: better |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 14 | -0.87 | 2.69 | provisional, 14 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 14 | -4.93 | 4.19 | provisional, 14 of 100 questions: no detectable difference |
| economy model vs controls | 10 | 10.96 | 13.67 | provisional, 10 of 100 questions: no detectable difference |
| helper model vs controls | 8 | 11.34 | 19.03 | provisional, 8 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 8 | 15.68 | 17.84 | provisional, 8 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 10 | 9.98 | 13.06 | provisional, 10 of 100 questions: no detectable difference |
| resolution source check vs controls | 2 | 1.42 | 0.13 | provisional, 2 of 100 questions: better |
