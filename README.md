<div align="center">

# Trajectory-Aware Vision-Language Models for End-to-End Autonomous Driving

**Ádám Márk Biró** · Master's thesis · Budapest University of Technology and Economics, 2026

Supervisors: Dr. Bálint Gyires-Tóth (BME TMIT), András Béres (AUMOVIO Hungary Kft.)

[Thesis (PDF)](#) · [Weights](https://huggingface.co/BiroAd/trajectory-aware-vlm) · [Reproduction guide](docs/vision_llm_lora_reproduce.md)

</div>

A planner for [NAVSIM](https://github.com/autonomousvision/navsim) built on the vision-language model
[Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B). The model adapts the backbone with LoRA and chooses its plan from a
fixed vocabulary of 16,384 trajectories, using six camera images, the ego state and the navigation command. Since the
vocabulary is fixed, the driving score of every candidate in every training scene is computed once in advance. This
score table trains the model beyond imitation. Score heads predict the sub-scores of every candidate, an auxiliary
decoder reconstructs bird's-eye-view maps, and reinforcement learning optimizes the expected score exactly over the
whole vocabulary. At test time, selection rules combine the policy with the score heads, and a consistency rule keeps the
plan close to the plan of the previous frame.

<p align="center">
  <img src="assets/readme/left_turn.gif" width="49%"> <img src="assets/readme/busy_traffic.gif" width="49%">
  <img src="assets/readme/stop_and_go.gif" width="49%"> <img src="assets/readme/right_turn.gif" width="49%">
</p>

Consecutive navtest frames (0.5 s apart) of four drives, with the plan (red), the 64 candidates the consistency rule
chooses from (purple) and the logged human trajectory (dashed). The car follows the recorded drive, so the speed shown is
the human's. The drives illustrate typical situations and are chosen by fixed rules among drives in which every plan
scores at least 0.8, so they show success cases ([`assets/readme/index.md`](assets/readme/index.md)). Failure cases are
discussed in Chapter 6 of the thesis.

## Contents

1. [Architecture](#architecture)
2. [Results](#results)
3. [Data and weights](#data-and-weights)
4. [Installation](#installation)
5. [Training](#training)
6. [Evaluation](#evaluation)
7. [Repository structure](#repository-structure)
8. [Citation](#citation)
9. [Acknowledgement](#acknowledgement)

## Architecture

<p align="center">
  <img src="assets/readme/architecture.png" width="80%">
</p>

The three front cameras and the three rear cameras are joined into two image strips, plus a zoomed crop of the road
ahead, which gives 208 visual tokens. Together with the ego state, the navigation command and eight learned planner
queries, they form one prompt for the language model. The hidden states of the planner queries feed two kinds of heads
over the 16,384 candidates of the GTRS trajectory vocabulary. The policy head gives a probability to every candidate, and
the score heads predict its eight driving sub-scores. A selection rule combines the two and outputs one candidate as the
plan. During training, an auxiliary decoder reconstructs bird's-eye-view semantics, the drivable area and the lane
direction from the image tokens.

In the figure, the blue modules are taken over from Qwen3.5-4B and stay frozen, with LoRA adapters in the vision encoder
and the language model. The green modules are added in this work and trained from scratch, and the dashed purple decoder
is used only during training.

The model is trained in four stages.

| Stage | Trained | Signal |
|---|---|---|
| 1. Head training | planner queries, ego-state encoder, query fusion, trajectory embeddings, policy and score heads (frozen backbone) | imitation and score losses |
| 2. LoRA training | + LoRA of the language model and the vision encoder, auxiliary decoder | score and auxiliary losses |
| 3. Policy training | projection, biases and scale of the policy head, on the frozen stage-2 features and trajectory embeddings | score-aware imitation |
| 4. Reinforcement learning | LoRA, planner queries, ego-state encoder, query fusion, trajectory embeddings, policy head | exact expected score with a KL penalty |

## Results

Official NAVSIM scores of the final model, as the mean and standard deviation of four full training runs. On navtest,
the selection rule is the mixture of policy and score heads with the consistency rule. On navhard, it is the shortlist of
the 256 best predicted candidates with the consistency rule.

| Benchmark | Mean ± SD of 4 runs | Best run |
|---|---|---|
| navtest PDMS (NAVSIM v1) | 91.8 ± 0.1 | 91.9 |
| navtest EPDMS (NAVSIM v2, human filter on) | 90.6 ± 0.2 | 90.9 |
| navtest EPDMS (human filter off) | 87.3 ± 0.2 | 87.5 |
| navhard two-stage EPDMS | 43.5 ± 0.7 | 44.4 (45.5 over all 9 runs of the recipe) |

The planner needs 195 ms per scene with the policy alone and 370 ms with the scorer, on one NVIDIA A100. The comparison
with published methods, the ablations and the analysis of the selection rules are in the thesis.

**Sub-scores.** [docs/results.md](docs/results.md) lists every sub-score behind these numbers: the final model per run,
and every model variant of the thesis (training stages and selection rules) on navtest with the PDMS of NAVSIM v1, on
navtest with the EPDMS of NAVSIM v2, and on both stages of navhard. It also has the per-class map quality of the
auxiliary decoder and the inference speed at every batch size. [docs/comparison.md](docs/comparison.md) has the complete
comparison tables with published methods on navtest (PDMS and EPDMS) and navhard, of which the thesis keeps a selection.

## Data and weights

Download the NAVSIM data as described in [docs/install.md](docs/install.md). The pipeline needs navtrain, navtest,
navhard two-stage and the nuPlan maps. The base model comes from Hugging Face.

```bash
hf download Qwen/Qwen3.5-4B
```

The trained weights are on Hugging Face at [BiroAd/trajectory-aware-vlm](https://huggingface.co/BiroAd/trajectory-aware-vlm). They are the final policy
(stage 4, epoch 1, `final_policy/stage4_rl_policy.ckpt`) and its scorer (stage 3, epoch 3,
`scorer/stage3_scorer.ckpt`, whose score heads the final rules use), each with its run configuration. The checkpoints
hold only the trained parameters, the LoRA adapters and the heads. The frozen backbone comes from Qwen3.5-4B.

```bash
hf download BiroAd/trajectory-aware-vlm --local-dir $NAVSIM_EXP_ROOT/release
```

Each folder of the download has the layout of a training run, so the evaluation scripts take it as `--run-dir`
([section 7](docs/vision_llm_lora_reproduce.md#7-evaluation) of the reproduction guide).

## Installation

Python 3.10 and CUDA 12. The versions are pinned in `requirements_vlm.txt`, and the resolved set of the thesis runs is in
`requirements_vlm_lock.txt`.

```bash
python3.10 -m venv ~/envs/navsim_vlm && source ~/envs/navsim_vlm/bin/activate
pip install torch==2.8.0 torchvision==0.23.0
pip install -r requirements.txt -c requirements_vlm.txt
pip install flash-linear-attention -c requirements_vlm.txt
pip install --no-deps -e .
# or the exact set: pip install -r requirements_vlm_lock.txt && pip install --no-deps -e .
```

Set the environment variables in [`bashrc`](bashrc) for your machine and `source bashrc`. Training logs to Weights &
Biases with your own key from `WANDB_API_KEY`. The thesis runs used four NVIDIA A100 GPUs with 40 GB.

## Training

The [reproduction guide](docs/vision_llm_lora_reproduce.md) gives every command and flag of the four stages, as plain
commands for one machine and as the SLURM scripts of the thesis runs. All settings of the final model (backbone, LoRA,
new modules, loss weights, learning rates, batch sizes, compute) are summarized in
[docs/configuration.md](docs/configuration.md). In short:

1. Cache the training features and the metric caches ([guide, section 5](docs/vision_llm_lora_reproduce.md#5-caches)).
2. Score all 16,384 candidates of every navtrain scene with the PDM scorer
   (`scripts/evaluation/score_codebook_trajectories.py`) and write the score targets into the cache
   (`scripts/training/cache_pdm_score_targets.py`).
3. Cache the auxiliary bird's-eye-view targets (`scripts/training/cache_aux_targets.py`).
4. Train the four stages with `navsim/planning/script/run_training.py` and `agent=vision_llm_lora_agent`
   ([guide, section 6](docs/vision_llm_lora_reproduce.md#6-training)). The four stages take about 30 hours on four A100 GPUs.

## Evaluation

The official scoring has two parts. A GPU job writes the raw outputs of the model for every scene, and the unchanged
NAVSIM scorer then applies a selection rule on the CPU, so several rules can be scored from one prediction run.

```bash
python scripts/evaluation/predict_vision_llm_lora.py --run-dir <run> --checkpoint <ckpt> \
    --splits navtest navhard_two_stage --out-dir $NAVSIM_EXP_ROOT/predictions/<name>
PRED=<name> SCORES_PRED=<scorer name> SPLIT=navtest SELECTION=mixture LAMBDA=10 \
    bash scripts/evaluation/run_vision_llm_lora_score_predictions_slurm.sh
```

The consistency rule (`scripts/evaluation/ec_aware_selection.py`), the navhard submission and the scripts for every
figure of the thesis are described in sections [7](docs/vision_llm_lora_reproduce.md#7-evaluation) to [9](docs/vision_llm_lora_reproduce.md#9-figures-and-gifs) of the guide.

## Repository structure

| Path | Content |
|---|---|
| `navsim/agents/vision_llm_lora/` | the planner, with model, features, prompt, heads, losses, RL objective and config |
| `navsim/agents/vision_llm_lora/codebook/` | the trajectory vocabulary of 16,384 candidates |
| `navsim/planning/script/config/common/agent/vision_llm_lora_agent.yaml` | agent configuration of the final model |
| `scripts/training/` | caching of features, score and auxiliary targets, SLURM training scripts |
| `scripts/evaluation/` | candidate scoring, prediction, selection rules, official scoring |
| `scripts/visualization/` | figures and GIFs of the thesis |
| `tests/` | CPU tests of the planner, which need no data or weights |
| everything else | the NAVSIM devkit, see its [documentation](docs/install.md) |

## Citation

```bibtex
@mastersthesis{biro2026trajectory,
  title  = {Trajectory-Aware Vision-Language Models for End-to-End Autonomous Driving},
  author = {Bir{\'o}, {\'A}d{\'a}m M{\'a}rk},
  school = {Budapest University of Technology and Economics},
  year   = {2026}
}
```

## Acknowledgement

This repository is built on the [NAVSIM](https://github.com/autonomousvision/navsim) devkit (Apache 2.0) and uses
[Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) as its backbone. The trajectory vocabulary is that of
[GTRS](https://github.com/NVlabs/GTRS). Thanks go to the supervisors, Dr. Bálint Gyires-Tóth and András Béres. The author
acknowledges KIFÜ (Governmental Agency for IT Development, Hungary) for awarding access to the Komondor HPC facility
based in Hungary.
