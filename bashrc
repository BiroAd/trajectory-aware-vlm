# Environment of this repository. Copy the values for your machine, then `source bashrc`.
export NUPLAN_MAP_VERSION="nuplan-maps-v1.0"
export NAVSIM_DEVKIT_ROOT=/path/to/trajectory-aware-vlm
export OPENSCENE_DATA_ROOT=/path/to/dataset
export NUPLAN_MAPS_ROOT=$OPENSCENE_DATA_ROOT/maps
export NAVSIM_EXP_ROOT=/path/to/exp
export HF_HOME=/path/to/hf_cache
# export WANDB_API_KEY=...   # your own key, for training logs

export PYTHONPATH=$NAVSIM_DEVKIT_ROOT${PYTHONPATH:+:$PYTHONPATH}
