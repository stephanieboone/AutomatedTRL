# Settings for the test-time scaling runs. Usually you change nothing here.

# Your ARC allocation (the account jobs are charged to).
# Leave empty: tts.sh finds it automatically if you have exactly one.
ACCOUNT=""

# Models (the same three the team uses). Remove one to skip it.
MODELS="qwen3-4b qwen3-8b smollm3-3b"

# Which TRL definitions go in the prompt (summary, expanded, narrative, detailed).
GUIDANCE="summary"

# Longest reasoning allowed per answer with thinking on (in tokens). Raise to 24000
# if the pilot shows many cut-off answers (see guide, Step 4).
MAX_TOKENS_THINKING=16000

# GPU and time per job (one job per model).
PARTITION="l40s_normal_q"
TIME_LIMIT="0-08:00:00"

# How vLLM is loaded inside the jobs: "module" = ARC's vLLM module (default).
# "venv" = your own install from: bash tts.sh install-vllm (use only if the module fails).
VLLM_SOURCE="module"
