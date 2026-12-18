# Configuration of the final model

The settings of the final model of the thesis, in detail. The thesis (Chapter 5) gives a summary and refers here. Every
command and Hydra flag that sets these values is in the [reproduction guide](vision_llm_lora_reproduce.md).

## Backbone

| Setting | Value |
|---|---|
| Model | [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B), about 4 billion parameters, frozen |
| Precision | weights in bfloat16, training in bfloat16 mixed precision |
| Vision encoder | Vision Transformer with 24 layers of width 1024, patch size 16 px, followed by a 2 × 2 merger (one token per 32 × 32 px) |
| Merger | layer normalisation of each patch, the 4 patches of a 2 × 2 group concatenated (4096), linear 4096 → 4096, GELU, linear 4096 → 2560 |
| Image tokens | 208 (two camera strips of 96 tokens, front zoom of 16) |
| Language model | 32 layers (8 full softmax attention, 24 Gated DeltaNet), hidden size 2560 |
| Positions | multimodal rotary position embedding of Qwen2-VL; effective only in the full-attention layers |
| Attention kernel | PyTorch scaled dot-product attention |

## LoRA adapters

| | Language model | Vision encoder |
|---|---|---|
| Rank r | 32 | 16 |
| Scaling α | 64 | 32 |
| Dropout | 0.1 | 0.1 |
| Target layers | `q_proj`, `k_proj`, `v_proj`, `o_proj` (full-attention layers); `in_proj_qkv`, `in_proj_z`, `out_proj` (Gated DeltaNet layers); `gate_proj`, `up_proj`, `down_proj` (MLP of every block) | `attn.qkv`, `attn.proj`, `linear_fc1`, `linear_fc2` (the last two also match the merger) |
| Trainable parameters | about 60.9 million | about 6.5 million |

Without the Gated DeltaNet projections, the adapters of the language model would change the mixing of the tokens only in
the 8 full-attention layers (the MLP adapters are in every block). Together, the two sets of adapters have about 67.5 million
parameters.

## Modules trained from scratch

| Module | Role | Main settings |
|---|---|---|
| Planner queries | collect the information for the plan from the language model | 8 queries |
| Query fusion | merges the 8 query outputs into one scene vector | linear projection, RMSNorm, GELU; vector of size 1024 |
| Trajectory embedding | turns each candidate trajectory into a vector | 6 Fourier frequencies, MLP with hidden size 256, vector of size 512, RMSNorm without gain |
| Policy head | gives the probability of each candidate | one logit per candidate, bounded by 30 tanh(z / 30) and multiplied by a learned scale in [e⁻², e²] (the temperature) |
| Score heads | predict the PDM sub-scores of each candidate | one head for each of the 8 sub-scores |
| Ego-state encoder | turns the velocity and the acceleration into tokens | scales of 15 m/s and 2 m/s², 4 Fourier frequencies |
| Auxiliary decoder | predicts bird's-eye-view maps during training | width 256, 2 layers, 8 heads, 20 × 16 queries of 4 m upsampled to a 160 × 128 grid with cells of 0.5 m, 36 lane direction bins |

The planner queries, query fusion, policy head, score heads and ego-state encoder have about 27.5 million parameters
together, of which 4.3 million belong to the score heads. The auxiliary decoder adds about 3.4 million parameters, used
only during training.

## Labels and selection rules

| Setting | Value |
|---|---|
| Soft labels | softmax(−d / T) over the codebook, temperature T = 1, heading weight w_ψ = 2.5 in the distance d |
| Mixture rule | log π + λ log (predicted total score), λ = 10 |
| Shortlist rule | the 256 candidates with the highest predicted total score, then the policy's choice among them |
| Consistency rule | the first of the 64 best candidates of the base rule that passes the two-frame extended comfort check against the plan chosen 0.5 s earlier |

## Training stages

The loss weights refer to the total loss of the thesis (Formula 4.11).

| Stage | Trained parameters | Loss weights | Checkpoint selection | Epochs |
|---|---|---|---|---|
| 1. Head training | planner queries, ego-state encoder, query fusion, trajectory embeddings, policy and score heads | λ_soft = λ_ed = 1, λ_score = λ_total = 1, plain soft labels | validation FDE (epoch 10 kept) | up to 20 |
| 2. LoRA training | stage-1 modules, LoRA of the language model and the vision encoder, auxiliary decoder (about 98.3 million parameters) | λ_score = λ_total = 5, λ_bev = λ_da = 3, λ_lh = 1, imitation off | proxy score of the score heads' best candidate | up to 10, early stopping |
| 3. Policy training | projection, biases and scale of the policy head (about 0.5 million parameters) | λ_soft = λ_ed = 1, score-aware labels | proxy score of the policy's choice | 4 |
| 4. Reinforcement learning | LoRA, planner queries, ego-state encoder, query fusion, trajectory embeddings, policy head; not the score heads (about 90.6 million parameters) | exact expected reward, β = 0.005 (also 0.02, 0.05 tested) | proxy score of the policy's choice (highest at the end of training, whose checkpoint is used) | 2 |

The auxiliary loss weights of stage 2 were set from the gradient norms on the adapters at the start of the stage, so that
the auxiliary maps and the score losses push the vision adapters with about the same strength. Measured over 40
training batches at the start of stage 2, the gradient norm of the unweighted soft cross-entropy is 44.7 on the
language-model adapters and 61.7 on the vision adapters, against 2.30 and 3.76 for the sub-score loss and 3.19 and 4.67
for the total-score loss, so at equal weights the imitation loss pushes the adapters 13 to 19 times harder than one
score term. In stage 4 the reference
policy is the stage-3 policy; its outputs are computed once for all training scenes and stored. The extended-comfort
variant adds the comfort with respect to the previous plan to the reward with a weight of 2 or 4. Both GRPO variants
sample groups of G = 32 candidates per scene.

## Optimization

| Setting | Value |
|---|---|
| Optimizer | AdamW, β₁ = 0.9, β₂ = 0.95, ε = 10⁻⁵ |
| Weight decay | 0.01, not on biases and normalization layers |
| Base learning rate | 5 × 10⁻⁴ |
| Schedule | linear warmup over the first 10 % of the optimizer steps of each stage, then cosine decay to 5 % of the peak |
| Gradient clipping | maximum norm 5.0 |
| Effective batch size | 128 scenes in all supervised stages |
| Per-GPU batch × accumulation | 8 × 4 in stages 1 and 3; 4 × 8 in stages 2 and 4 (backbone activations kept for the backward pass) |
| Seeds | stages 2–4 of the final model and of the variant without auxiliary losses repeated with 4 seeds; the RL stage of the final model trained 6 times from the same start |

Learning-rate multipliers of the parameter groups, relative to the base learning rate:

| Parameter group | Stage 1 | Stage 2 | Stage 3 | Stage 4 |
|---|---|---|---|---|
| Heads and planner queries | 1.0 | 0.10 | 1.0 | 0.20 |
| Ego-state encoder | 1.0 | 0.12 | – | 0.12 |
| LoRA of the language model | – | 0.20 | – | 0.20 |
| LoRA of the vision encoder | – | 0.10 | – | 0.10 |
| Auxiliary decoder | – | 1.0 | – | – |

In stage 3 only the projection, the biases and the scale of the policy head are trained, and in stage 4 the score
heads receive no gradient. In stage 1 the output normalisation gain of the ego-state encoder keeps 0.12. A dash marks a group that is not
trained in that stage.

## Compute

Approximate training time of the final model on four NVIDIA A100 GPUs with 40 GB (Komondor, KIFÜ):

| Stage | Epochs | Wall-clock time | GPU-hours |
|---|---|---|---|
| 1. Head training | 20 | 15 h | 60 |
| 2. LoRA training | 9 | 10.5 h | 42 |
| 3. Policy training | 4 | 3.5 h | 14 |
| 4. Reinforcement learning | 2 | 2.6 h | 10.5 |
| Total | | about 31.5 h | about 126 |

The precomputed candidate scores and the auxiliary targets were generated once on CPU nodes and are shared by all runs.
