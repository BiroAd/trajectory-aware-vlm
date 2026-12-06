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

Weights of the planner from the master's thesis *Trajectory-Aware Vision-Language Models for End-to-End Autonomous
Driving* (Ádám Márk Biró, Budapest University of Technology and Economics, 2026). Code, installation and the full
reproduction guide are in the GitHub repository:
[BiroAd/trajectory-aware-vlm](https://github.com/BiroAd/trajectory-aware-vlm).

The planner adapts [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) with LoRA and chooses its plan from a fixed
vocabulary of 16,384 trajectories, using six camera images, the ego state and the navigation command. A policy head gives
a probability to every candidate and eight score heads predict its NAVSIM sub-scores. Selection rules combine the two at
test time.

## Files

| Folder | Model | Files |
|---|---|---|
| `final_policy/` | stage 4, reinforcement learning (`rl3_b0.005`, epoch 1) | `checkpoints/epochs/epoch-epoch=01.ckpt`, `code/hydra/overrides.yaml` |
| `scorer/` | stage 3 (`p3_aux_policy`, epoch 3), whose score heads the final rules use | `checkpoints/merged/epoch-epoch=03.ckpt`, `code/hydra/overrides.yaml` |

Each folder has the layout of a training run, so the scripts of the repository take it as `--run-dir`.

The checkpoints hold only the trained parameters, the LoRA adapters of the language model and the vision encoder, the
planner queries, the ego-state encoder and the heads. The frozen backbone is loaded from Qwen/Qwen3.5-4B.

## Usage

```bash
huggingface-cli download Qwen/Qwen3.5-4B
huggingface-cli download BiroAd/trajectory-aware-vlm --local-dir $NAVSIM_EXP_ROOT/release
```

Predictions and official scores follow section 7 of the reproduction guide in the GitHub repository. Predict both
models, then score the final policy with the scorer's sub-scores.

```bash
python scripts/evaluation/predict_vision_llm_lora.py --run-dir $NAVSIM_EXP_ROOT/release/scorer \
    --checkpoint checkpoints/merged/epoch-epoch=03.ckpt --splits navtest navhard_two_stage --out-dir $NAVSIM_EXP_ROOT/predictions/scorer
python scripts/evaluation/predict_vision_llm_lora.py --run-dir $NAVSIM_EXP_ROOT/release/final_policy \
    --checkpoint checkpoints/epochs/epoch-epoch=01.ckpt --splits navtest navhard_two_stage --out-dir $NAVSIM_EXP_ROOT/predictions/final
PRED=final SCORES_PRED=scorer SPLIT=navtest SELECTION=mixture LAMBDA=10 \
    bash scripts/evaluation/run_vision_llm_lora_score_predictions_slurm.sh
```

## Results

Official NAVSIM scores, mean and standard deviation of four full training runs. These weights are one of the four runs
(seed 0).

| Benchmark | Selection rule | Mean ± SD of 4 runs | This checkpoint |
|---|---|---|---|
| navtest PDMS (NAVSIM v1) | mixture | 91.8 ± 0.1 | 91.8 |
| navtest EPDMS (NAVSIM v2) | mixture + consistency | 90.6 ± 0.2 | 90.6 |
| navhard two-stage EPDMS | shortlist + consistency | 43.5 ± 0.7 | 43.4 |

## Training data

NAVSIM navtrain (OpenScene, derived from nuPlan). The model was trained and evaluated only on these splits.

## Limitations

The planner predicts a trajectory for the NAVSIM benchmark from logged sensor data. It was evaluated in non-reactive and
two-stage simulation only and is not intended for use in a vehicle.

## Citation

```bibtex
@mastersthesis{biro2026trajectory,
  title  = {Trajectory-Aware Vision-Language Models for End-to-End Autonomous Driving},
  author = {Bir{\'o}, {\'A}d{\'a}m M{\'a}rk},
  school = {Budapest University of Technology and Economics},
  year   = {2026}
}
```
