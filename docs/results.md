# Detailed results

This page lists the sub-scores behind the results of the thesis, for every model variant, on navtest with the PDMS of
NAVSIM v1, on navtest with the EPDMS of NAVSIM v2, and on navhard. All values are in percent. The thesis keeps only the
final model and the comparison with other methods. Scores are computed with the NAVSIM devkit 2.1.2 plus its fix of the
human filter, which equals devkit 2.2 (see the thesis, Section 6.1).

Abbreviations: NC no at-fault collision, DAC drivable area compliance, DDC driving direction compliance, TLC traffic
light compliance, EP ego progress, TTC time to collision, LK lane keeping, HC history comfort, EC extended comfort,
C the comfort term of NAVSIM v1. Zero is the share of scenes scored zero. In the tables, ↑ marks the metrics for which a higher value is better and ↓ those for which a lower
value is better.

How to read the variant tables. From the second stage on, every value is the mean of the four full runs of the
pipeline. The first stage, the imitation-only model and the human driver are single runs. The rows of the second stage
are named after the losses that trained it. The score heads stay frozen after the second stage, so their row in the
fourth stage repeats the second stage. Each rule uses the score heads of its own start model as the scorer. The rows
marked "no aux." belong to the pipeline trained without the auxiliary losses.

## Evaluation setup

Two checks behind the evaluation protocol (thesis, Section 6.1). Scores in this section are between 0 and 1.

### Rule for navhard chosen on the warmup split

The public `warmup_two_stage` split is a subset of navhard. It holds 8 of the 225 scene groups of navhard, with 16
real and 204 synthetic frames. On it, the shortlist of 256 candidates with the consistency rule over 64 candidates is
the best rule in both seeds checked, and it is also the best rule on all of navhard. Because the 8 groups are part of
navhard, the combined navhard score of this rule was rebuilt with the official aggregation over the other 217 groups
and compared with the score over all 225 groups.

| Seed | All 225 groups | Without the 8 warmup groups (217) | Change |
|---|---|---|---|
| 0 | 0.4411 | 0.4407 | −0.0004 |
| 1 | 0.4538 | 0.4512 | −0.0026 |

### Standard error of the validation proxy

The proxy score of a model is the mean of its per-scene scores over the 18,179 validation scenes of navtrain. Its
standard error is the standard deviation of the per-scene scores divided by √18,179, about 0.003. Two models are
compared on the same scenes. The difference of their scores is computed in every scene, and the standard error of the
mean difference is the standard deviation of these per-scene differences divided by √18,179. It lies between 0.001
and 0.003 for the ablations of the thesis, mostly 0.002, because two similar models gain and lose in mostly the same
scenes. Both cover only the choice of scenes, not the variation between training runs.

## Final model

Mean ± standard deviation of the four full runs, followed by the four runs. Selection rule on navtest: the mixture of
policy and score heads (PDMS), and the mixture with the consistency rule (EPDMS). On navhard: the shortlist of 256
candidates with the consistency rule.

### navtest, PDMS (NAVSIM v1)

| Metric | Mean ± SD | Run 1 | Run 2 | Run 3 | Run 4 |
|---|---|---|---|---|---|
| NC ↑ | 98.1 ± 0.1 | 98.2 | 98.0 | 98.1 | 98.2 |
| DAC ↑ | 98.6 ± 0.1 | 98.5 | 98.6 | 98.5 | 98.6 |
| TTC ↑ | 97.5 ± 0.1 | 97.5 | 97.5 | 97.5 | 97.4 |
| EP ↑ | 89.0 ± 0.1 | 88.9 | 89.0 | 89.1 | 89.0 |
| C (v1 comfort) ↑ | 99.1 ± 0.1 | 99.1 | 98.9 | 99.0 | 99.1 |
| PDMS ↑ | 91.8 ± 0.1 | 91.8 | 91.8 | 91.8 | 91.9 |

The logged human trajectory, scored with this pipeline: NC 100.0, DAC 100.0, TTC 100.0, EP 87.4, C 99.6, PDMS 94.7
(94.8 in the NAVSIM paper, which is used in the comparison with published methods).

### navtest, EPDMS (NAVSIM v2) and navhard

| Metric | navtest | Human driver | navhard stage 1 | navhard stage 2 |
|---|---|---|---|---|
| NC ↑ | 98.1 ± 0.1 | 100.0 | 95.2 ± 0.2 | 86.2 ± 0.6 |
| DAC ↑ | 98.3 ± 0.1 | 100.0 | 94.6 ± 0.2 | 86.3 ± 0.8 |
| DDC ↑ | 99.4 ± 0.0 | 99.8 | 99.6 ± 0.2 | 92.3 ± 0.6 |
| TLC ↑ | 99.9 ± 0.0 | 100.0 | 99.8 ± 0.2 | 98.3 ± 0.1 |
| EP ↑ | 88.8 ± 0.1 | 87.4 | 76.2 ± 0.6 | 75.6 ± 0.5 |
| TTC ↑ | 97.5 ± 0.1 | 100.0 | 94.8 ± 0.4 | 84.5 ± 0.8 |
| LK ↑ | 95.4 ± 0.1 | 100.0 | 94.1 ± 0.3 | 54.3 ± 1.3 |
| HC ↑ | 98.2 ± 0.0 | 98.1 | 96.6 ± 0.2 | 95.9 ± 0.7 |
| EC ↑ | 91.3 ± 0.4 | 90.1 | 76.9 ± 1.1 | 78.2 ± 1.8 |
| Score ↑ | 90.6 ± 0.2 | 94.5 | 78.6 ± 0.5 | 54.6 ± 0.6 |
| Combined navhard EPDMS ↑ | | | 43.5 ± 0.7 | |

With the human filter left out of the score, as in devkit 2.0 to 2.1.2, the navtest EPDMS of the final model is
87.3 ± 0.2 and that of the human driver 90.3. The human driver reaches 100.0 on LK and TLC only because the filter
waives the scenes it fails; without the filter it scores 87.4 and 97.4.

## Model variants

### navtest, PDMS (NAVSIM v1)

For the PDMS, the score heads and the rules based on them combine the predicted sub-scores with the weights of the
PDMS instead of those of the EPDMS. The PDMS has no extended comfort, so the final rule on this score is the mixture.

| Stage | Rule | PDMS ↑ | NC ↑ | DAC ↑ | TTC ↑ | EP ↑ | C ↑ | Zero ↓ |
|---|---|---|---|---|---|---|---|---|
| Human | Logged | 94.7 | 100.0 | 100.0 | 100.0 | 87.4 | 99.6 | 0.0 |
| 1 | Policy | 78.8 | 96.1 | 86.6 | 95.0 | 87.0 | 99.8 | 16.2 |
|  | Score heads | 81.2 | 97.8 | 93.5 | 96.5 | 79.2 | 86.5 | 8.3 |
| 2 | Imitation, policy | 80.4 | 96.6 | 87.8 | 95.7 | 87.3 | 99.8 | 14.7 |
|  | Scores, heads | 87.2 | 96.8 | 97.3 | 95.8 | 86.9 | 90.9 | 5.7 |
|  | Scores and aux., heads | 87.9 | 96.8 | 97.8 | 95.9 | 87.5 | 91.2 | 5.2 |
| 3 | Policy | 86.2 | 97.3 | 93.8 | 96.4 | 87.3 | 99.9 | 8.5 |
|  | Shortlist | 89.3 | 97.4 | 97.4 | 96.7 | 87.2 | 98.7 | 5.0 |
| 4 | Policy | 91.5 | 97.9 | 98.2 | 97.3 | 89.3 | 99.1 | 3.8 |
|  | Score heads | 87.9 | 96.8 | 97.8 | 95.9 | 87.5 | 91.2 | 5.2 |
|  | Shortlist | 91.0 | 97.8 | 98.6 | 97.2 | 88.0 | 98.0 | 3.5 |
|  | Mixture | 91.8 | 98.1 | 98.6 | 97.5 | 89.0 | 99.1 | 3.2 |
|  | Policy + consistency | 91.2 | 97.9 | 97.9 | 97.3 | 89.3 | 99.1 | 4.1 |
|  | Score heads + consistency | 87.1 | 97.0 | 98.3 | 96.2 | 84.5 | 89.5 | 4.6 |
|  | Shortlist + consistency | 90.3 | 97.8 | 98.6 | 97.2 | 86.4 | 97.2 | 3.5 |
|  | Mixture + consistency | 91.5 | 98.1 | 98.3 | 97.5 | 88.8 | 99.0 | 3.5 |
| 4, no aux. | Mixture | 90.7 | 97.7 | 97.9 | 97.1 | 88.6 | 99.3 | 4.3 |

### navtest, EPDMS (NAVSIM v2)

| Stage | Rule | EPDMS ↑ | NC ↑ | DAC ↑ | DDC ↑ | TLC ↑ | EP ↑ | TTC ↑ | LK ↑ | HC ↑ | EC ↑ | Zero ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Human | Logged | 94.5 | 100.0 | 100.0 | 99.8 | 100.0 | 87.4 | 100.0 | 100.0 | 98.1 | 90.1 | 0.0 |
| 1 | Policy | 76.9 | 96.1 | 86.6 | 97.2 | 99.7 | 87.0 | 95.0 | 93.3 | 98.3 | 80.5 | 16.9 |
|  | Score heads | 75.6 | 98.2 | 95.1 | 99.3 | 99.8 | 74.6 | 96.8 | 91.9 | 96.7 | 14.7 | 6.8 |
| 2 | Imitation, policy | 78.5 | 96.6 | 87.8 | 97.9 | 99.8 | 87.3 | 95.7 | 94.2 | 98.2 | 81.1 | 15.3 |
|  | Scores, heads | 80.4 | 97.1 | 97.8 | 99.4 | 99.8 | 83.9 | 96.1 | 93.2 | 97.7 | 21.1 | 5.2 |
|  | Scores and aux., heads | 81.2 | 97.1 | 98.2 | 99.5 | 99.8 | 84.7 | 96.2 | 93.4 | 97.8 | 22.7 | 4.8 |
| 3 | Policy | 84.3 | 97.3 | 93.8 | 98.6 | 99.8 | 87.3 | 96.4 | 95.3 | 98.3 | 81.0 | 9.0 |
|  | Shortlist | 86.7 | 97.6 | 97.6 | 99.3 | 99.8 | 85.7 | 96.9 | 94.3 | 98.0 | 74.9 | 4.9 |
| 4 | Policy | 89.1 | 97.9 | 98.2 | 99.4 | 99.9 | 89.3 | 97.3 | 95.6 | 98.2 | 76.9 | 4.0 |
|  | Score heads | 81.2 | 97.1 | 98.2 | 99.5 | 99.8 | 84.7 | 96.2 | 93.4 | 97.8 | 22.7 | 4.8 |
|  | Shortlist | 88.2 | 97.9 | 98.7 | 99.5 | 99.9 | 86.8 | 97.2 | 94.8 | 98.0 | 72.2 | 3.5 |
|  | Mixture | 89.4 | 98.1 | 98.5 | 99.4 | 99.9 | 88.8 | 97.5 | 95.4 | 98.2 | 76.8 | 3.5 |
|  | Policy + consistency | 90.2 | 97.9 | 97.9 | 99.3 | 99.9 | 89.3 | 97.3 | 95.6 | 98.2 | 91.1 | 4.4 |
|  | Score heads + consistency | 84.7 | 97.0 | 98.3 | 99.5 | 99.8 | 84.5 | 96.2 | 93.5 | 97.9 | 58.9 | 4.8 |
|  | Shortlist + consistency | 89.4 | 97.8 | 98.6 | 99.6 | 99.9 | 86.4 | 97.2 | 94.8 | 98.0 | 86.2 | 3.6 |
|  | Mixture + consistency | 90.6 | 98.1 | 98.3 | 99.4 | 99.9 | 88.8 | 97.5 | 95.4 | 98.2 | 91.3 | 3.7 |
| 4, no aux. | Mixture + consistency | 89.4 | 97.7 | 97.6 | 99.3 | 99.9 | 88.4 | 97.0 | 94.9 | 98.3 | 91.9 | 4.8 |

### navhard, two-stage EPDMS

The combined EPDMS is the mean over scene groups of the product of the two stage scores. The human driver has no navhard reference,
since the synthetic scenes have no logged future.

Stage one, real scenes:

| Stage | Rule | Combined EPDMS ↑ | Stage-1 score ↑ | NC ↑ | DAC ↑ | DDC ↑ | TLC ↑ | EP ↑ | TTC ↑ | LK ↑ | HC ↑ | EC ↑ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Policy | 17.0 | 54.4 | 94.2 | 66.2 | 94.4 | 99.6 | 83.4 | 91.8 | 87.1 | 97.6 | 71.6 |
|  | Score heads | 26.4 | 63.7 | 97.7 | 87.6 | 98.9 | 100.0 | 64.8 | 96.9 | 90.7 | 95.1 | 9.8 |
| 2 | Imitation, policy | 18.9 | 58.6 | 94.7 | 71.1 | 96.4 | 99.3 | 83.3 | 93.3 | 89.3 | 97.8 | 67.1 |
|  | Scores, heads | 34.4 | 69.8 | 95.5 | 94.5 | 99.2 | 99.9 | 71.8 | 95.3 | 93.1 | 96.2 | 12.8 |
|  | Scores and aux., heads | 36.0 | 69.9 | 94.4 | 95.0 | 99.2 | 99.8 | 73.2 | 94.4 | 94.0 | 96.5 | 14.3 |
| 3 | Policy | 25.7 | 66.6 | 94.3 | 80.8 | 96.2 | 99.6 | 84.0 | 93.3 | 92.5 | 97.6 | 68.5 |
|  | Shortlist | 37.2 | 73.6 | 95.4 | 91.6 | 99.2 | 99.8 | 77.3 | 95.2 | 93.3 | 96.7 | 55.2 |
| 4 | Policy | 36.5 | 76.0 | 94.9 | 92.7 | 98.9 | 99.8 | 80.9 | 94.4 | 94.3 | 97.4 | 60.5 |
|  | Score heads | 36.0 | 69.9 | 94.4 | 95.0 | 99.2 | 99.8 | 73.2 | 94.4 | 94.0 | 96.5 | 14.3 |
|  | Shortlist | 40.5 | 76.3 | 95.1 | 95.2 | 99.6 | 99.8 | 76.4 | 94.8 | 94.3 | 96.6 | 51.4 |
|  | Mixture | 39.3 | 77.6 | 95.1 | 94.6 | 99.2 | 99.8 | 79.7 | 94.7 | 94.2 | 97.4 | 60.5 |
|  | Policy + consistency | 39.5 | 78.3 | 95.1 | 91.8 | 98.9 | 99.8 | 80.9 | 94.6 | 94.1 | 97.4 | 85.9 |
|  | Score heads + consistency | 39.0 | 72.7 | 94.6 | 94.7 | 99.2 | 99.8 | 73.3 | 94.5 | 93.8 | 96.5 | 41.5 |
|  | Shortlist + consistency | 43.5 | 78.6 | 95.2 | 94.5 | 99.6 | 99.8 | 76.2 | 94.8 | 94.1 | 96.6 | 76.9 |
|  | Mixture + consistency | 41.9 | 80.2 | 95.3 | 94.0 | 99.2 | 99.8 | 79.7 | 94.9 | 94.4 | 97.4 | 87.0 |
| 4, no aux. | Shortlist + consistency | 41.9 | 77.4 | 95.7 | 93.7 | 99.2 | 100.0 | 75.4 | 95.5 | 93.5 | 96.4 | 74.6 |

Stage two, synthetic scenes:

| Stage | Rule | Stage-2 score ↑ | NC ↑ | DAC ↑ | DDC ↑ | TLC ↑ | EP ↑ | TTC ↑ | LK ↑ | HC ↑ | EC ↑ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Policy | 30.2 | 75.1 | 57.3 | 76.7 | 97.9 | 84.1 | 73.7 | 45.2 | 95.7 | 66.6 |
|  | Score heads | 40.4 | 87.6 | 73.8 | 89.1 | 98.6 | 66.9 | 85.8 | 50.5 | 94.9 | 13.2 |
| 2 | Imitation, policy | 32.2 | 76.7 | 59.5 | 77.0 | 98.5 | 84.2 | 74.8 | 44.6 | 96.0 | 65.6 |
|  | Scores, heads | 48.4 | 87.5 | 84.0 | 92.5 | 98.5 | 72.3 | 85.8 | 53.4 | 94.7 | 17.8 |
|  | Scores and aux., heads | 50.2 | 88.1 | 86.3 | 92.4 | 98.3 | 73.4 | 86.8 | 53.5 | 95.3 | 17.3 |
| 3 | Policy | 38.2 | 79.7 | 70.4 | 83.7 | 98.3 | 84.7 | 77.0 | 46.2 | 96.0 | 61.5 |
|  | Shortlist | 50.1 | 85.5 | 83.2 | 91.1 | 98.4 | 76.1 | 83.7 | 53.0 | 95.9 | 60.1 |
| 4 | Policy | 47.5 | 82.7 | 81.5 | 89.7 | 98.5 | 82.8 | 79.6 | 47.7 | 95.6 | 58.2 |
|  | Score heads | 50.2 | 88.1 | 86.3 | 92.4 | 98.3 | 73.4 | 86.8 | 53.5 | 95.3 | 17.3 |
|  | Shortlist | 52.4 | 85.9 | 85.6 | 92.1 | 98.4 | 76.0 | 84.1 | 53.5 | 96.1 | 56.2 |
|  | Mixture | 50.0 | 83.0 | 84.3 | 90.8 | 98.3 | 80.3 | 81.1 | 48.9 | 95.9 | 60.7 |
|  | Policy + consistency | 50.0 | 82.3 | 81.8 | 89.7 | 98.4 | 82.8 | 79.6 | 47.5 | 96.0 | 85.6 |
|  | Score heads + consistency | 52.3 | 87.8 | 86.5 | 91.9 | 98.2 | 73.5 | 86.4 | 53.9 | 95.2 | 40.8 |
|  | Shortlist + consistency | 54.6 | 86.1 | 86.3 | 92.3 | 98.4 | 75.6 | 84.5 | 54.3 | 95.8 | 78.2 |
|  | Mixture + consistency | 51.9 | 82.9 | 84.0 | 90.9 | 98.1 | 80.7 | 81.2 | 49.1 | 95.7 | 86.2 |
| 4, no aux. | Shortlist + consistency | 53.3 | 86.1 | 85.3 | 91.7 | 98.4 | 73.6 | 84.7 | 53.7 | 95.4 | 78.8 |

## First stage

Ablations of the first stage (thesis, Sections 6.5.1 and 6.5.2), one run each, on the validation part of navtrain.
ADE and FDE are those of the epoch with the lowest validation FDE, and the proxy is the score of the policy's most
likely plan at its best evaluated epoch (values between 0 and 1, "–" = not evaluated).

Head and training settings, with the soft cross-entropy only:

| Head | Settings | ADE (m) ↓ | FDE (m) ↓ | Proxy ↑ |
|---|---|---|---|---|
| Linear classifier | 4 planner queries, label temperature 1 | 0.986 | 2.349 | 0.651 |
| Linear classifier | hidden layer of 1,024 units | 0.975 | 2.320 | – |
| Linear classifier | dropout 0.4 | 0.980 | 2.369 | – |
| Linear classifier | weight decay 0.1 | 0.990 | 2.361 | – |
| Linear classifier | learning rate 0.3 × the base rate | 0.969 | 2.366 | – |
| Linear classifier | 8 planner queries | 0.966 | 2.297 | – |
| Linear classifier | label temperature 2 | 0.942 | 2.213 | – |
| Trajectory embedding | 4 planner queries, label temperature 1 | 0.858 | 2.069 | 0.676 |
| Trajectory embedding | label temperature 2 | 0.861 | 2.061 | – |
| Trajectory embedding | label temperature 2, 8 planner queries | 0.845 | 2.010 | – |

Losses, with the trajectory embedding head:

| Losses | Settings | ADE (m) ↓ | FDE (m) ↓ | Proxy, policy ↑ | Proxy, score heads ↑ |
|---|---|---|---|---|---|
| Cross-entropy + expected distance | label temperature 2, 4 planner queries | 0.837 | 2.014 | – | – |
| Cross-entropy + expected distance | label temperature 2, 8 planner queries | 0.829 | 1.981 | 0.692 | – |
| Cross-entropy + expected distance | label temperature 1, 8 planner queries | 0.822 | 1.971 | 0.689 | – |
| Expected distance only | label temperature 1, 8 planner queries | 0.984 | 2.452 | – | – |
| + score losses | label temperature 1, 8 planner queries | 0.821 | 1.974 | 0.699 | 0.746 |
| + score losses + total-score loss (first stage of the final model) | label temperature 1, 8 planner queries | 0.815 | 1.957 | 0.698 | 0.755 |
| + score losses + score-aware labels | label temperature 1, 8 planner queries | 0.835 | 1.983 | 0.720 | 0.749 |
| + score losses + total-score loss + score-aware labels | label temperature 1, 8 planner queries | 0.824 | 1.969 | 0.722 | 0.762 |
| Repeat of the first stage of the final model | label temperature 1, 8 planner queries | – | 1.967 | – | – |

The rows starting with "+" add to cross-entropy + expected distance with label temperature 1 and 8 planner queries. The score heads choose
the candidate with the best predicted total score. The score-aware labels raise the drivable area of the
policy's choice on the proxy from 0.817 to 0.841, at the same ego progress, 0.846 (both at epoch 12). Without the
cross-entropy, the entropy of the policy collapses within two epochs. The repeat ran the same configuration with the
code of the past-inputs ablation and no past inputs.

## Imitation accuracy

Imitation accuracy and driving quality of models that start from the same first stage and use no auxiliary losses
(thesis, Section 6.4.2). Every row is the most likely plan of the policy, a single run (seed 0). FDE and proxy are
measured on the validation part of navtrain; the proxy is the score of the selected plan without extended comfort and
without the human filter (values between 0 and 1). The official scores and sub-scores are on navtest (EPDMS of NAVSIM
v2 unless marked), navhard is the two-stage EPDMS. The second stage trained with the score losses alone does not train
the policy, so its row is the policy of the first stage on the features of this stage (navhard stage one 59.1, stage
two 38.1).

| Stage | FDE (m) ↓ | Proxy ↑ | PDMS ↑ | EPDMS ↑ | navhard ↑ | DAC ↑ | EP ↑ | EC ↑ | Zero ↓ |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.96 | 0.698 | 78.8 | 76.9 | 17.0 | 86.6 | 87.0 | 80.5 | 16.9 |
| 2, imitation | 1.84 | 0.721 | 80.4 | 78.5 | 18.9 | 87.8 | 87.3 | 81.1 | 15.3 |
| 2, scores | 2.54 | 0.743 | 82.6 | 79.7 | 23.6 | 90.5 | 88.0 | 74.1 | 13.4 |
| 3, no aux. | 1.96 | 0.777 | 85.2 | 83.2 | 23.4 | 92.8 | 87.4 | 80.5 | 10.1 |
| 4, no aux. | 2.71 | 0.840 | 90.2 | 87.8 | 35.9 | 97.2 | 89.3 | 77.5 | 5.5 |

The last row is the third-stage policy after reinforcement learning (β = 0.005, epoch 1): its FDE rises from 1.96 to
2.71 m while every driving score rises. Over the four full runs of the final pipeline (with the auxiliary losses), the
validation FDE of the policy rises in the same way, from 1.97 to 2.81 ± 0.12 m, while the proxy score of its choice
rises from 0.789 to 0.857.

The imitation-only second stage (row "2, imitation") was trained for all 10 epochs. Its proxy peaked at epoch 7
(0.721), and epochs 8 and 9 stayed within its standard error, so the row shows epoch 7.

## Auxiliary decoder

Quality of the maps of the frozen auxiliary decoder of the second stage on 3,000 validation scenes, read from its own
backbone, from the backbone after reinforcement learning, and from the second-stage backbone trained without the
auxiliary losses (a lower bound, since the decoder never saw these features).

| Metric | Own backbone | After RL | Without auxiliary losses |
|---|---|---|---|
| Mean IoU of the semantic map ↑ | 0.228 | 0.196 | 0.108 |
| IoU of the drivable area ↑ | 0.841 | 0.791 | 0.552 |
| Accuracy of the lane direction ↑ | 0.865 | 0.821 | 0.513 |
| IoU of road ↑ | 0.676 | 0.635 | 0.453 |
| IoU of walkway ↑ | 0.459 | 0.374 | 0.141 |
| IoU of lane centerline ↑ | 0.050 | 0.037 | 0.007 |
| IoU of static objects ↑ | 0.000 | 0.000 | 0.000 |
| IoU of vehicles ↑ | 0.184 | 0.131 | 0.041 |
| IoU of pedestrians ↑ | 0.002 | 0.001 | 0.005 |

## Reinforcement learning

The reinforcement learning stage of the final model with the exact objective at KL weight β = 0.005 was trained six times from
the same start model, the third stage of the first full run, with different seeds (thesis, Sections 6.1 and 6.6.2).
Seed 0 is the first run of the final model. Scores are between 0 and 1, with the rule named in each row: the mixture of
policy and score heads, the policy alone, the policy with the consistency rule over 64 candidates, or the shortlist of
256 candidates.

| Metric | Seed 0 | Seed 1 | Seed 2 | Seed 3 | Seed 4 | Seed 5 | Mean ± SD | Range |
|---|---|---|---|---|---|---|---|---|
| navtest PDMS, mixture ↑ | 0.9178 | 0.9171 | 0.9165 | 0.9151 | 0.9177 | 0.9171 | 0.9169 ± 0.0010 | 0.9151–0.9178 |
| navtest EPDMS, mixture ↑ | 0.8948 | 0.8945 | 0.8916 | 0.8925 | 0.8951 | 0.8943 | 0.8938 ± 0.0014 | 0.8916–0.8951 |
| navtest EPDMS, policy ↑ | 0.8920 | 0.8925 | 0.8886 | 0.8916 | 0.8931 | 0.8934 | 0.8918 ± 0.0017 | 0.8886–0.8934 |
| navhard EPDMS, shortlist ↑ | 0.412 | 0.420 | 0.417 | 0.410 | 0.397 | 0.404 | 0.410 ± 0.009 | 0.397–0.420 |
| navtest PDMS, policy ↑ | 0.9143 | 0.9142 | 0.9131 | 0.9140 | 0.9141 | 0.9150 | 0.9141 ± 0.0006 | 0.9131–0.9150 |
| navtest EPDMS, policy + consistency ↑ | 0.9027 | 0.9026 | 0.8994 | 0.9028 | 0.9029 | 0.9025 | 0.9022 ± 0.0014 | 0.8994–0.9029 |
| navtest EC, policy ↑ | 0.780 | 0.779 | 0.763 | 0.786 | 0.787 | 0.787 | 0.780 ± 0.009 | 0.763–0.787 |
| navhard EPDMS, policy ↑ | 0.365 | 0.378 | 0.375 | 0.368 | 0.383 | 0.355 | 0.371 ± 0.010 | 0.355–0.383 |
| navhard EPDMS, policy + consistency ↑ | 0.393 | 0.410 | 0.411 | 0.401 | 0.410 | 0.385 | 0.402 ± 0.011 | 0.385–0.411 |

Variants of this stage that were trained once, the other KL weights and extended comfort in the reward, start from the
same third-stage model as these runs, so the thesis compares them with the standard deviation of these six runs
(Section 6.1). A difference of two single runs counts if it exceeds 2.57 · SD · √2, where 2.57 is the 97.5% quantile of
the t-distribution with 5 degrees of freedom. Computed from the unrounded per-seed scores, this gives 0.0036 on the
navtest PDMS with the mixture and 0.0022 with the policy, 0.0063 on the navtest EPDMS with the policy and
0.0049 with the policy and the consistency rule, 0.033 on the navtest EC of the policy, and 0.031, 0.037
and 0.039 on navhard with the shortlist, the policy, and the policy with the consistency rule. Every verdict of the
thesis on the KL weight and on extended comfort in the reward is the same with these thresholds as with the pooled
threshold of Formula 6.1.

The two variants of GRPO were trained once each, from the same start model with seed 0 and otherwise the same recipe,
with 32 sampled candidates per scene. Dr. GRPO does not divide the advantages by the standard deviation of the rewards
in the group. KL is the divergence from the start model in nats, and the proxy is the validation score of the selected
plan (0.789 for the start model).

| Objective | KL | Proxy ↑ | navtest PDMS, mixture ↑ | navtest EPDMS, mixture ↑ | navtest EPDMS, policy ↑ | navhard EPDMS, shortlist ↑ |
|---|---|---|---|---|---|---|
| Exact (seed 0) | 3.06 | 0.855 | 0.9178 | 0.8948 | 0.8920 | 0.412 |
| Dr. GRPO | 2.87 | 0.858 | 0.9159 | 0.8939 | 0.8924 | 0.393 |
| GRPO | 12.73 | 0.762 | 0.8609 | 0.8026 | 0.7750 | 0.349 |

Dr. GRPO is compared with the mean of the six runs of the exact objective. It differs by −0.0010 on the navtest PDMS,
+0.0001 and +0.0005 on the navtest EPDMS with the mixture and with the policy, and −0.017 on navhard. Divided by the
standard error of the difference between one run and the mean of six, SD · √(1 + 1/6), this gives t = −0.92, 0.07, 0.28
and −1.86, all below 2.57, the 97.5% quantile of the t-distribution with 5 degrees of freedom, so no difference is
detected (computed from the unrounded per-seed scores above). Its navtest scores lie inside the range of the six runs,
and its navhard score just below it. The policy of standard GRPO scores zero in 15.6% of the navtest scenes, against 3.9% for Dr. GRPO. Its
loss of 0.092 on the navtest EPDMS with the mixture is 66 times the standard deviation of the six runs.

### Extended comfort in the reward

The reward of this stage with the extended comfort of each candidate (with respect to the plan of the previous frame)
added at weight 2 or 4, against the first run of the final model, all trained once at KL weight β = 0.005 from the same start
(thesis, Section 6.6.3). Scores between 0 and 1. The PDMS of the two variants with the consistency rule was not
computed; the PDMS contains no extended comfort, so the rule cannot gain there.

| Reward | Rule | navtest PDMS ↑ | navtest EPDMS ↑ | EC ↑ | EP ↑ | navhard EPDMS ↑ |
|---|---|---|---|---|---|---|
| Without EC | Policy | 0.9143 | 0.8920 | 0.780 | 0.892 | 0.365 |
| EC, weight 2 | Policy | 0.9095 | 0.8943 | 0.851 | 0.879 | 0.376 |
| EC, weight 4 | Policy | 0.9051 | 0.8913 | 0.870 | 0.870 | 0.379 |
| Without EC | Policy + consistency | 0.9123 | 0.9027 | 0.915 | 0.892 | 0.393 |
| EC, weight 2 | Policy + consistency | – | 0.8996 | 0.941 | 0.879 | 0.396 |
| EC, weight 4 | Policy + consistency | – | 0.8943 | 0.948 | 0.869 | 0.397 |

## Selection rules

Every selection rule of the final model in each of the four full runs (thesis, Section 6.7). All rules of one run
choose from the same predictions of that run. The score heads are those of the second stage of each run. Scores are
between 0 and 1. In every run, the mixture is the best rule on the PDMS, the mixture with the consistency rule on the
navtest EPDMS, and the shortlist with the consistency rule on navhard, and the consistency rule raises every base rule
on the navtest EPDMS and on navhard and lowers it on the PDMS. Within one run, two rules are compared scene by scene on
the same 12,146 navtest scenes. In the first run, the standard error of these paired differences on the navtest EPDMS
lies between 0.0005 and 0.0016 for the rules compared, about 0.001, far below the differences between the rules.
On navhard, no per-scene standard error was computed, and two rules are compared through their paired differences
over the four runs, like the seed pairs (t-distribution with 3 degrees of freedom, 3.18 standard errors). The
consistency rule gains 0.026 to 0.031 over every base rule (t = 7.2 to 12.3), the shortlist gains 0.041 over the policy
(t = 8.6), and the shortlist with the consistency rule gains 0.016 over the mixture with it (t = 6.1). The shortlist
without the consistency rule leads the mixture by 0.013 in every run, but with t = 3.0 just below 3.18.

navtest, PDMS (NAVSIM v1):

| Rule | Run 1 | Run 2 | Run 3 | Run 4 | Mean |
|---|---|---|---|---|---|
| Policy | 0.9143 | 0.9137 | 0.9136 | 0.9169 | 0.9146 |
| Score heads | 0.8792 | 0.8784 | 0.8785 | 0.8799 | 0.8790 |
| Shortlist | 0.9110 | 0.9102 | 0.9102 | 0.9101 | 0.9104 |
| Mixture | 0.9178 | 0.9180 | 0.9183 | 0.9190 | 0.9183 |
| Policy + consistency | 0.9123 | 0.9107 | 0.9102 | 0.9139 | 0.9118 |
| Score heads + consistency | 0.8724 | 0.8678 | 0.8724 | 0.8722 | 0.8712 |
| Shortlist + consistency | 0.9025 | 0.9018 | 0.9042 | 0.9035 | 0.9030 |
| Mixture + consistency | 0.9151 | 0.9141 | 0.9151 | 0.9172 | 0.9154 |

navtest, EPDMS (NAVSIM v2):

| Rule | Run 1 | Run 2 | Run 3 | Run 4 | Mean |
|---|---|---|---|---|---|
| Policy | 0.8920 | 0.8905 | 0.8893 | 0.8937 | 0.8914 |
| Score heads | 0.8122 | 0.8086 | 0.8125 | 0.8133 | 0.8117 |
| Shortlist | 0.8829 | 0.8817 | 0.8822 | 0.8832 | 0.8825 |
| Mixture | 0.8948 | 0.8933 | 0.8932 | 0.8955 | 0.8942 |
| Policy + consistency | 0.9027 | 0.9007 | 0.9004 | 0.9042 | 0.9020 |
| Score heads + consistency | 0.8481 | 0.8423 | 0.8473 | 0.8491 | 0.8467 |
| Shortlist + consistency | 0.8941 | 0.8927 | 0.8952 | 0.8944 | 0.8941 |
| Mixture + consistency | 0.9062 | 0.9050 | 0.9056 | 0.9086 | 0.9064 |

navhard, two-stage EPDMS:

| Rule | Run 1 | Run 2 | Run 3 | Run 4 | Mean |
|---|---|---|---|---|---|
| Policy | 0.365 | 0.373 | 0.367 | 0.353 | 0.365 |
| Score heads | 0.363 | 0.354 | 0.361 | 0.363 | 0.360 |
| Shortlist | 0.412 | 0.400 | 0.410 | 0.400 | 0.405 |
| Mixture | 0.391 | 0.397 | 0.392 | 0.392 | 0.393 |
| Policy + consistency | 0.393 | 0.397 | 0.394 | 0.396 | 0.395 |
| Score heads + consistency | 0.399 | 0.385 | 0.386 | 0.390 | 0.390 |
| Shortlist + consistency | 0.434 | 0.427 | 0.444 | 0.434 | 0.435 |
| Mixture + consistency | 0.422 | 0.413 | 0.421 | 0.421 | 0.419 |

### Synthetic scenes of navhard: shortlist against policy

Scene-by-scene comparison of the policy and the shortlist of the 256 candidates with the highest predicted scores (without the consistency rule) in the first run
(thesis, Section 6.7.4). Each scene is counted once, without the weights of the second stage.

| | navhard stage one (450 real scenes) | navhard stage two (5,462 synthetic scenes) |
|---|---|---|
| Policy fails (≤ 0.3), shortlist succeeds (≥ 0.8) | | 114 (2.1%) |
| Shortlist fails (≤ 0.3), policy succeeds (≥ 0.8) | | 52 (1.0%) |
| Scenes scored 0, policy | 12.4% | 34.3% |
| Scenes scored 0, shortlist | 9.6% | 29.6% |

## Error analysis

Losses of the final model by sub-score (thesis, Section 6.8). One sub-score at a time is set to its perfect value in
every scene, with the others unchanged, and the score is recomputed. Scores are between 0 and 1.

navtest, mixture with weight λ = 10 + consistency, first run only (the four runs lie within 0.004 on the navtest EPDMS).
navtest EPDMS 0.9062, so 0.094 is lost, and 3.8% of the scenes score 0. "At human level" sets the sub-score to the
human driver's value in each scene instead of to the perfect value.

| Metric | Mean | Failing scenes | Gain if perfect | Gain at human level |
|---|---|---|---|---|
| NC | 0.982 | 1.8% | +0.012 | +0.012 |
| DAC | 0.982 | 1.8% | +0.015 | +0.015 |
| DDC | 0.994 | 1.0% | +0.005 | +0.004 |
| TLC | 0.999 | 0.1% | +0.001 | +0.001 |
| EP | 0.887 | 58.3% (partial) | +0.034 | +0.009 |
| TTC | 0.976 | 2.4% | +0.002 | +0.002 |
| LK | 0.954 | 4.6% | +0.005 | +0.005 |
| HC | 0.983 | 1.7% | +0.002 | +0.000 |
| EC | 0.916 | 8.4% | +0.008 | +0.002 |

navhard, shortlist of 256 candidates + consistency, mean over the four runs (SD over runs at most 0.006 for every gain).
Two-stage EPDMS 0.435 ± 0.007, stage one 0.786, stage two 0.546. Scenes scored 0, each counted once without the
weights of the second stage, 10.0% in stage one and 29.6% in stage two. Because the two stages are multiplied, a
perfect stage two would raise the two-stage EPDMS to 0.786 and a perfect stage one only to 0.546.

| Metric | Stage one, mean / failing | Stage two, mean / failing | Gain if perfect in both stages | Stage one only | Stage two only |
|---|---|---|---|---|---|
| NC | 0.952 / 4.9% | 0.862 / 11.9% | +0.073 | +0.013 | +0.054 |
| DAC | 0.946 / 5.5% | 0.863 / 15.1% | +0.097 | +0.023 | +0.069 |
| DDC | 0.996 / 0.8% | 0.923 / 15.3% | +0.037 | +0.001 | +0.035 |
| TLC | 0.999 / 0.2% | 0.984 / 1.2% | +0.007 | +0.000 | +0.006 |
| EP | 0.762 / 70.7% (partial) | 0.756 / 60.3% (partial) | +0.100 | +0.041 | +0.053 |
| TTC | 0.948 / 5.2% | 0.845 / 13.6% | +0.005 | +0.001 | +0.004 |
| LK | 0.941 / 5.9% | 0.543 / 49.0% | +0.030 | +0.004 | +0.026 |
| HC | 0.966 / 3.4% | 0.959 / 5.3% | +0.005 | +0.002 | +0.002 |
| EC | 0.769 / 23.1% | 0.783 / 26.2% | +0.028 | +0.016 | +0.012 |

### Reactive traffic

The same saved predictions of one policy, the reinforcement learning stage with KL weight β = 0.02 and the policy rule (argmax),
scored on navtest with the official non-reactive traffic and with the reactive traffic of navhard, in which the other
road users respond to the ego vehicle (thesis, Section 6.8). All 12,146 scenes are valid in both. The reactive row is a
diagnostic, not an official navtest score.

| Traffic | navtest EPDMS ↑ | NC ↑ | DAC ↑ | DDC ↑ | TLC ↑ | EP ↑ | TTC ↑ | LK ↑ | HC ↑ | EC ↑ | Scenes scored 0 ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Non-reactive (official) | 0.8950 | 0.9814 | 0.9795 | 0.9925 | 0.9988 | 0.8891 | 0.9756 | 0.9565 | 0.9831 | 0.8208 | 4.07% |
| Reactive | 0.8926 | 0.9778 | 0.9795 | 0.9925 | 0.9988 | 0.8916 | 0.9769 | 0.9565 | 0.9831 | 0.8208 | 4.45% |

Both rows score the same predictions, so the two are compared scene by scene. The paired difference of the navtest
EPDMS over the 12,146 scenes is −0.0025 ± 0.0015 (mean ± standard error), below 1.96 standard errors. 11% of the scenes
change, 847 for the better and 527 for the worse.

## Inference speed

One forward pass on one NVIDIA A100 40 GB in bfloat16, with real validation inputs (10 warm-up and 50 timed
iterations).

| Batch size | Latency per batch ↓ | Scenes per second | Peak memory |
|---|---|---|---|
| 1 | 175 ms | 5.7 | 9.2 GB |
| 2 | 178 ms | 11.2 | 9.2 GB |
| 4 | 204 ms | 19.6 | 9.4 GB |
| 8 | 379 ms | 21.1 | 9.7 GB |
| 16 | 736 ms | 21.7 | 10.3 GB |
| 32 | 1.41 s | 22.7 | 11.4 GB |
| 64 | 2.74 s | 23.3 | 13.8 GB |
