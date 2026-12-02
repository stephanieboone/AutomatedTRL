#!/bin/bash
# One script for everything. Run from the trl_tts folder:
#   bash tts.sh setup        one time: small Python environment + model files (10-30 min)
#   bash tts.sh check        checks data, prompt, models, vLLM module (seconds)
#   bash tts.sh smoke        3 tiny GPU jobs (5 validation projects, 2 answers) to test everything
#   bash tts.sh pilot        3 jobs: 30 validation projects, 8 answers
#   bash tts.sh full         3 jobs: all 235 test projects, 8 answers  (the real experiment)
#   bash tts.sh status       your jobs and how many answers are saved so far
#   bash tts.sh results test (or validation)  tables and figures in results/
#   bash tts.sh package      makes for_github.zip to upload to GitHub
#   bash tts.sh install-vllm only if ARC's vLLM module fails (see guide)
set -e
cd "$(dirname "$0")"
source ./config.sh
PY="$HOME/envs/tts-analysis/bin/python"

need_env() {
    if [ ! -x "$PY" ]; then echo "Run first: bash tts.sh setup"; exit 1; fi
}

find_account() {
    if [ -n "$ACCOUNT" ]; then return; fi
    mapfile -t accts < <(sacctmgr -n -P show assoc user="$USER" format=account 2>/dev/null | sort -u | grep -v '^$')
    if [ "${#accts[@]}" -eq 1 ]; then
        ACCOUNT="${accts[0]}"
    elif [ "${#accts[@]}" -eq 0 ]; then
        echo "No ARC allocation found for $USER. Ask your PI to add you to one (see guide, step 1)."; exit 1
    else
        echo "You have several allocations: ${accts[*]}"
        echo "Open config.sh, put the one to use in ACCOUNT=\"...\", save, and run this again."; exit 1
    fi
}

submit_all() {   # $1 = split, $2 = options
    find_account
    mkdir -p outputs/logs
    echo "Allocation: $ACCOUNT"
    for m in $MODELS; do
        jid=$(sbatch --parsable --account="$ACCOUNT" --partition="$PARTITION" --gres=gpu:1 \
              --cpus-per-task=8 --time="$TIME_LIMIT" --job-name="tts_$m" \
              --output="outputs/logs/${m}_%j.log" slurm/run_model.sbatch "$m" "$1" "$2")
        echo "  submitted $m as job ${jid%%;*} -> log: outputs/logs/${m}_${jid%%;*}.log"
    done
    echo "Check progress with: bash tts.sh status"
}

case "$1" in
  setup)
    if [ ! -x "$PY" ]; then
        echo "Creating ~/envs/tts-analysis ..."
        if ! python3 -m venv ~/envs/tts-analysis 2>/dev/null; then
            curl -LsSf https://astral.sh/uv/install.sh | sh
            "$HOME/.local/bin/uv" venv --python 3.12 ~/envs/tts-analysis
        fi
    fi
    "$PY" -m pip install --quiet --upgrade pip
    "$PY" -m pip install --quiet pandas scikit-learn matplotlib huggingface_hub
    echo "Python packages ready."
    "$PY" get_models.py
    echo; "$PY" check_setup.py ;;
  check)   need_env; "$PY" check_setup.py ;;
  smoke)   submit_all validation "--k 2 --limit 5 --smoke" ;;
  pilot)   submit_all validation "--k 8 --limit 30" ;;
  full)    submit_all test "--k 8" ;;
  status)
    squeue -u "$USER" -o "%.10i %.16j %.3t %.10M %R" || true
    echo; echo "Answers saved so far (lines per file):"
    for d in smoke validation test; do
        ls outputs/$d/*.jsonl >/dev/null 2>&1 && wc -l outputs/$d/*.jsonl
    done; true ;;
  results) need_env; "$PY" analyze.py --split "${2:-test}" ;;
  package)
    need_env
    "$PY" - <<'PYEOF'
import os, shutil
ign = shutil.ignore_patterns("__pycache__", "*.pyc")
if os.path.exists("for_github"):
    shutil.rmtree("for_github")
os.makedirs("for_github/tts")
for f in ["README.md", "tts.sh", "config.sh", "common.py", "run_vllm.py", "get_models.py",
          "check_setup.py", "analyze.py", ".gitignore"]:
    shutil.copy(f, "for_github/tts/")
for d in ["slurm", "team_files", "results", "reference", "notes"]:
    shutil.copytree(d, f"for_github/tts/{d}", ignore=ign)
shutil.make_archive("for_github", "zip", "for_github", "tts")
print("Made for_github.zip: code, results, notes. No raw outputs, data copies or model files.")
PYEOF
    ;;
  install-vllm)
    curl -LsSf https://astral.sh/uv/install.sh | sh
    "$HOME/.local/bin/uv" venv --python 3.12 ~/envs/tts-vllm
    VIRTUAL_ENV=~/envs/tts-vllm "$HOME/.local/bin/uv" pip install "vllm==0.11.0"
    echo "Now open config.sh and set VLLM_SOURCE=\"venv\"." ;;
  *) sed -n '2,13p' "$0" ;;
esac
