# Slot scores

Scored 2026-12-02T16:58:46+00:00. Questions logged: 139; resolved and scored: 3; annulled: 0; not resolved yet: 136.
Challenger variant(s) in the data: base_rate_first.
Rule: adopt only with at least 100 scored questions and a gain above 2 standard errors.

Score: 0 = no better than an uninformed forecast; higher is better (see score_slots.py).

| Slot | Questions | Mean score |
|---|---|---|
| challenger | 3 | 23.95 |
| control_1 | 3 | 27.16 |
| control_2 | 3 | 26.94 |
| lineup_1_forecaster_2_economy | 2 | 55.64 |
| lineup_submitted | 3 | 26.64 |
| shadow_economy_1 | 2 | 55.64 |
| shadow_economy_2 | 2 | 55.64 |
| shadow_forecaster_medium_1 | 2 | 56.44 |
| shadow_helper_1 | 2 | 57.24 |

## Comparisons: tournament and MiniBench only

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 1 | 0.0 | - | too early (1 question) |
| control_1 vs control_2 (noise check) | 1 | 0.0 | - | too early (1 question) |

## Comparisons: all logged questions

| Comparison | Questions | Mean difference | Standard error | Reading |
|---|---|---|---|---|
| challenger vs controls | 3 | -3.1 | 2.87 | provisional, 3 of 100 questions: no detectable difference |
| control_1 vs control_2 (noise check) | 3 | 0.22 | 0.72 | provisional, 3 of 100 questions: no detectable difference |
| economy model vs controls | 2 | 59.76 | 65.32 | provisional, 2 of 100 questions: no detectable difference |
| helper model vs controls | 2 | 61.36 | 63.72 | provisional, 2 of 100 questions: no detectable difference |
| forecaster at medium effort vs controls | 2 | 60.56 | 64.51 | provisional, 2 of 100 questions: no detectable difference |
| 1 forecaster + 2 economy vs submitted line-up | 2 | 60.37 | 65.16 | provisional, 2 of 100 questions: no detectable difference |
