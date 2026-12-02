"""Shared helpers for the test-time scaling (TTS) experiments.

Uses only the Python standard library, so it works both inside ARC's vLLM
module (for the GPU jobs) and in the small analysis environment.

- Data:   data/splits/{validation,test}.jsonl  (copies of the team's splits)
- Prompt: team_files/build_prompt.py + trl_def.py (unchanged team files)
- Models: the three models the team uses, with the sampling settings from
          each model card, and where to find their files on ARC.
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEAM_DIR = os.path.join(HERE, "team_files")
sys.path.insert(0, TEAM_DIR)

from build_prompt import build_prompt        # noqa: E402  (team file, unchanged)
from trl_def import guidance_conditions      # noqa: E402  (team file, unchanged)

OUTPUT_DIR = os.path.join(HERE, "outputs")
RESULTS_DIR = os.path.join(HERE, "results")
SPLITS = ["validation", "test"]
GUIDANCE_CHOICES = list(guidance_conditions)   # summary, expanded, narrative, detailed
DEFAULT_GUIDANCE = "summary"

# ------------------------------------------------------------------ models
# Sampling settings: Qwen3 model card (thinking: T=0.6, top_p=0.95, top_k=20, min_p=0;
# non-thinking: T=0.7, top_p=0.8, top_k=20, min_p=0). SmolLM3 model card: T=0.6, top_p=0.95.
MODELS = {
    "qwen3-4b": {"hf": "Qwen/Qwen3-4B",
                 "think": dict(temperature=0.6, top_p=0.95, top_k=20, min_p=0.0),
                 "nothink": dict(temperature=0.7, top_p=0.8, top_k=20, min_p=0.0)},
    "qwen3-8b": {"hf": "Qwen/Qwen3-8B",
                 "think": dict(temperature=0.6, top_p=0.95, top_k=20, min_p=0.0),
                 "nothink": dict(temperature=0.7, top_p=0.8, top_k=20, min_p=0.0)},
    "smollm3-3b": {"hf": "HuggingFaceTB/SmolLM3-3B",
                   "think": dict(temperature=0.6, top_p=0.95),
                   "nothink": dict(temperature=0.6, top_p=0.95)},
}
MY_MODELS_DIR = os.path.expanduser("~/trl_models")       # where get_models.py downloads
SHARED_MODELS_DIR = "/common/data/models"                # ARC's shared copies


def _find_config(folder, depth=4):
    """Return the folder that holds config.json (handles plain and Hugging Face cache layouts)."""
    if os.path.isfile(os.path.join(folder, "config.json")):
        return folder
    for d in range(1, depth + 1):
        hits = sorted(glob.glob(os.path.join(folder, *(["*"] * d), "config.json")))
        if hits:
            return os.path.dirname(hits[-1])
    return None


def resolve_model(key):
    """(path, where) for a model: ARC's shared copy if present, else your download, else (None, None)."""
    org, name = MODELS[key]["hf"].split("/")
    candidates = []
    if os.path.isdir(SHARED_MODELS_DIR):
        for entry in sorted(os.listdir(SHARED_MODELS_DIR)):
            low = entry.lower()
            if low in (name.lower(), f"{org}--{name}".lower(), f"models--{org}--{name}".lower()):
                candidates.append((os.path.join(SHARED_MODELS_DIR, entry), "ARC shared copy"))
    candidates.append((os.path.join(MY_MODELS_DIR, name), "your download"))
    for folder, where in candidates:
        if os.path.isdir(folder):
            found = _find_config(folder)
            if found:
                return found, where
    return None, None


# -------------------------------------------------------------------- data
def data_path(split):
    for folder in [os.path.join(HERE, "data", "splits"), os.path.join(HERE, "..", "data", "splits")]:
        path = os.path.join(folder, f"{split}.jsonl")
        if os.path.exists(path):
            return os.path.abspath(path)
    raise SystemExit(f"Can't find {split}.jsonl in {HERE}/data/splits/.")


def load_split(split, limit=None):
    """List of dicts: project_id (str), text, label (int 1-9)."""
    rows = []
    with open(data_path(split), encoding="utf-8") as f:
        for line in f:
            if line.strip():
                r = json.loads(line)
                rows.append({"project_id": str(r["project_id"]), "text": r["text"], "label": int(r["label"])})
    return rows[:limit] if limit else rows


# ------------------------------------------------------------------ prompt
def build_messages(project_text, guidance=DEFAULT_GUIDANCE):
    """The team's chat prompt: one user message; answer = a single integer."""
    return build_prompt(project_text, guidance_conditions[guidance], {"prompt_format": "chat"})


# ----------------------------------------------------------------- parsing
_ONLY_RE = re.compile(r"^\W*(?:TRL\s*[:=\-]?\s*)?([1-9])\W*$", re.IGNORECASE)   # "5", "**5**", "TRL 5."
_JSON_RE = re.compile(r'"trl"\s*:\s*"?([1-9])"?(?!\d)', re.IGNORECASE)            # {"trl": 5}
_LEAD_RE = re.compile(r"^\W*(?:TRL\s*[:=\-]?\s*)?([1-9])[ \t.*]*(?:\n|$)", re.IGNORECASE)  # "7\n\nJustification: ..."
_TRL_RE = re.compile(r"TRL\s*[:=\-]?\s*\**\s*([1-9])(?!\d)", re.IGNORECASE)       # "... TRL: 5"
_DIGIT_RE = re.compile(r"(?<![\d.])([1-9])(?![\d.])")


def parse_trl(text, thinking=False):
    """The TRL (1-9) in a model's final answer, or None.

    With thinking on, the reasoning ends with '</think>'. If that tag is
    missing, the answer was cut off mid-thought, so we return None rather
    than guess from the reasoning.
    """
    if not text:
        return None
    if "</think>" in text:
        text = text.split("</think>")[-1]
    elif thinking:
        return None
    s = text.strip()
    m = _ONLY_RE.match(s) or _JSON_RE.search(s) or _LEAD_RE.match(s)
    if m:   # a bare answer, {"trl": N}, or an answer on its own first line followed by an explanation
        return int(m.group(1))
    found = _TRL_RE.findall(s)
    if found:
        return int(found[-1])
    digits = set(_DIGIT_RE.findall(s))
    if len(s) <= 40 and len(digits) == 1:
        return int(digits.pop())
    return None


# ------------------------------------------------------------ output files
def run_name(model_key, thinking, guidance):
    return f"{model_key}_think-{'on' if thinking else 'off'}_{guidance}"


def output_path(split, name, smoke=False):
    if smoke:
        folder, fname = os.path.join(OUTPUT_DIR, "smoke"), f"{split}_{name}.jsonl"
    else:
        folder, fname = os.path.join(OUTPUT_DIR, split), f"{name}.jsonl"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, fname)


def already_done(out_path, k=1):
    """Project_ids that already have at least k saved answers (for resuming)."""
    counts = {}
    if os.path.exists(out_path):
        with open(out_path, encoding="utf-8") as f:
            for line in f:
                try:
                    pid = str(json.loads(line)["project_id"])
                except (json.JSONDecodeError, KeyError):
                    continue  # half-written last line from a stopped job
                counts[pid] = counts.get(pid, 0) + 1
    return {pid for pid, n in counts.items() if n >= k}
