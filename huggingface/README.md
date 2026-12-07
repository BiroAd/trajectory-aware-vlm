---
license: apache-2.0
base_model: Qwen/Qwen3.5-4B
library_name: pytorch
tags:
  - autonomous-driving
  - trajectory-planning
  - navsim
  - lora
  - vision-language-model
---

# Trajectory-Aware Vision-Language Planner for NAVSIM

These are the weights of the planner from the master's thesis *Trajectory-Aware Vision-Language Models for End-to-End
Autonomous Driving* (Ádám Márk Biró, Budapest University of Technology and Economics, 2026). The code, installation
steps and full reproduction guide are in the GitHub repository
[BiroAd/trajectory-aware-vlm](https://github.com/BiroAd/trajectory-aware-vlm).

The planner adapts Qwen3.5-4B with LoRA. It picks its plan from a fixed vocabulary of 16,384 trajectories, using six
camera images, the ego state and the navigation command. A policy head gives each candidate a probability, and eight
score heads predict its NAVSIM sub-scores. At test time, selection rules combine the two.

## Files

| File | Model | Size |
|---|---|---|
| `final_policy/stage4_rl_policy.ckpt` | stage 4: reinforcement learning (RL-3, β = 0.005), epoch 1 | 364 MB |
| `final_policy/code/hydra/overrides.yaml` | its training settings | |
| `scorer/stage3_scorer.ckpt` | stage 3: policy head on the frozen stage-2 model, epoch 3; the final rules use its score heads | 395 MB |
| `scorer/code/hydra/overrides.yaml` | its training settings | |

Each folder has the layout of a training run, so the repository's scripts accept it as `--run-dir`. The scripts read
only the `++agent.config.*` lines of `overrides.yaml` to rebuild the model.

The checkpoints hold only trained parameters, in float32:

- the LoRA adapters of the language model and the vision encoder;
- the planner queries;
- the ego-state encoder;
- the heads.

The frozen backbone is loaded from Qwen/Qwen3.5-4B. The score heads stayed frozen during the RL stage, so
`stage4_rl_policy.ckpt` does not include them. The final rules take the sub-scores from `stage3_scorer.ckpt`, the RL
stage's start model. `stage3_scorer.ckpt` also contains the auxiliary BEV decoder.

## Usage

Set up the repository and the NAVSIM data as its reproduction guide describes. You need at least the navtest and
navhard_two_stage splits and their metric caches. Then download the base model and these weights:

```bash
hf download Qwen/Qwen3.5-4B
hf download BiroAd/trajectory-aware-vlm --local-dir $NAVSIM_EXP_ROOT/release
```

Predict with both models, then score the final policy using the scorer's sub-scores. This follows section 7 of the
reproduction guide.

```bash
for m in scorer:stage3_scorer final_policy:stage4_rl_policy; do
  python scripts/evaluation/predict_vision_llm_lora.py --run-dir $NAVSIM_EXP_ROOT/release/${m%%:*} \
      --checkpoint ${m##*:}.ckpt --splits navtest navhard_two_stage \
      --original-sensor-path $OPENSCENE_DATA_ROOT/sensor_blobs/test --out-dir $NAVSIM_EXP_ROOT/predictions/${m%%:*}
done
# NAVSIM v2 EPDMS on navtest with the mixture rule (log p + 10 · log predicted score)
PRED=final_policy SCORES_PRED=scorer SPLIT=navtest SELECTION=mixture LAMBDA=10 \
    bash scripts/evaluation/run_vision_llm_lora_score_predictions_slurm.sh
```

The best rules add a consistency step, `scripts/evaluation/ec_aware_selection.py`, before the scoring. The reproduction
guide gives these commands.

## Results

The table gives official NAVSIM scores as the mean and standard deviation of four full training runs. These weights are
one of the four runs (seed 0).

| Benchmark | Selection rule | Mean ± SD of 4 runs | This checkpoint |
|---|---|---|---|
| navtest PDMS (NAVSIM v1) | mixture | 91.8 ± 0.1 | 91.8 |
| navtest EPDMS (NAVSIM v2) | mixture + consistency | 90.6 ± 0.2 | 90.6 |
| navhard two-stage EPDMS | shortlist + consistency | 43.5 ± 0.7 | 43.4 |

## Training data

The model was trained on NAVSIM navtrain (OpenScene, derived from nuPlan). It was trained and evaluated only on NAVSIM
splits.

## Limitations

The planner predicts trajectories for the NAVSIM benchmark from logged sensor data. It was evaluated only in
non-reactive and two-stage simulation. It is not intended for use in a vehicle.

## Citation

```bibtex
@mastersthesis{biro2026trajectory,
  title  = {Trajectory-Aware Vision-Language Models for End-to-End Autonomous Driving},
  author = {Bir{\'o}, {\'A}d{\'a}m M{\'a}rk},
  school = {Budapest University of Technology and Economics},
  year   = {2026}
}
```
