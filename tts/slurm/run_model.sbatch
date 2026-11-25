#!/bin/bash -l
# One model, thinking off then thinking on. Submitted by tts.sh, which also sets
# the account, partition, GPU, time limit and log file. Arguments:
#   $1 = model key (qwen3-4b, qwen3-8b, smollm3-3b)
#   $2 = split (validation or test)
#   $3 = extra options for run_vllm.py (e.g. "--k 8 --limit 30")
set -e
cd "$SLURM_SUBMIT_DIR"
source ./config.sh
MODEL="$1"; SPLIT="$2"; EXTRA="$3"
THINK_MAX="${MAX_TOKENS_THINKING:-16000}"
export TMPDIR="${TMPDIR:-/tmp}"

if [ "$VLLM_SOURCE" = "venv" ]; then
    source ~/envs/tts-vllm/bin/activate
    export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
    PY=(python)
else
    # ARC's vLLM module runs vLLM inside an Apptainer container. We run our script
    # with the container's own Python, using the same settings as ARC's `vllm` command.
    module load vLLM
    SIF=$(type vllm 2>/dev/null | grep -o '/[^ ]*\.sif' | head -1)
    if [ -z "$SIF" ]; then SIF=$(ls /common/containers/vllm/vllm-openai-*.sif | sort -V | tail -1); fi
    mkdir -p "$TMPDIR/torch_compile_cache"
    BINDS=(--bind /common/data/models --bind "$TMPDIR" --bind "$PWD"
           --bind "$TMPDIR/torch_compile_cache:$HOME/.cache/vllm/torch_compile_cache")
    if [ -d /projects ]; then BINDS+=(--bind /projects); fi
    if [ -d "$HOME/trl_models" ]; then BINDS+=(--bind "$HOME/trl_models"); fi
    PY=(apptainer exec --nv --cleanenv --containall "${BINDS[@]}" --pwd "$PWD" --ipc
        --env "TMPDIR=$TMPDIR" --env HF_HUB_OFFLINE=1 --env TOKENIZERS_PARALLELISM=false
        "$SIF" python3)
    echo "Container: $SIF"
fi

echo "Job $SLURM_JOB_ID | model $MODEL | split $SPLIT | options: $EXTRA"
echo "Node $(hostname) | GPU $(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null)"
echo "vLLM $("${PY[@]}" -c 'import vllm; print(vllm.__version__)')"
"${PY[@]}" run_vllm.py --model "$MODEL" --thinking off --split "$SPLIT" --guidance "$GUIDANCE" $EXTRA
"${PY[@]}" run_vllm.py --model "$MODEL" --thinking on  --split "$SPLIT" --guidance "$GUIDANCE" \
    --max-tokens "$THINK_MAX" --max-model-len $(( THINK_MAX + 4500 )) $EXTRA
echo "All done."
