"""Check everything before submitting jobs. Run by `bash tts.sh check`. Takes seconds."""
import os
import subprocess

ok = True


def check(label, good, detail=""):
    global ok
    ok &= bool(good)
    print(f"[{'OK' if good else 'PROBLEM'}] {label}" + (f" - {detail}" if detail else ""))


from common import (GUIDANCE_CHOICES, HERE, MODELS, SPLITS, build_messages, load_split,  # noqa: E402
                    parse_trl, resolve_model)

# 1. Data
for split in SPLITS:
    rows = load_split(split)
    labels = [r["label"] for r in rows]
    check(f"data/splits/{split}.jsonl", len(rows) > 0, f"{len(rows)} projects, TRL {min(labels)}-{max(labels)}")

# 2. Prompt
first = load_split("test")[0]["text"]
for g in GUIDANCE_CHOICES:
    msgs = build_messages(first, g)
    check(f"team prompt, guidance '{g}'", msgs[0]["role"] == "user", f"{len(msgs[0]['content']):,} characters")
print("\n----- What the models receive (first test project, guidance 'summary', first 900 characters) -----")
print(build_messages(first, "summary")[0]["content"][:900])
print("----- end of example -----\n")

# 3. Answer reader
cases = [("5", False, 5), ("**7**", False, 7), ('{"trl": 3}', False, 3), ("TRL: 6", False, 6),
         ("<think>maybe 4 or 5</think>\n\n5", True, 5), ("<think>still thinking about 4", True, None),
         ("10", False, None), ("I cannot tell.", False, None)]
bad = [(t, exp, parse_trl(t, th)) for t, th, exp in cases if parse_trl(t, th) != exp]
check("answer reader", not bad, "all test cases pass" if not bad else f"failures: {bad}")

# 4. Models
for key in MODELS:
    path, where = resolve_model(key)
    check(f"model {key}", path is not None, f"{where}: {path}" if path else "not found - run: bash tts.sh setup")

# 5. vLLM module on ARC
try:
    out = subprocess.run(["bash", "-lc", "module -t avail vLLM 2>&1"], capture_output=True, text=True,
                         timeout=60).stdout
    found = [line.strip() for line in out.splitlines() if "vllm" in line.lower() and not line.endswith(":")]
    check("ARC vLLM module", bool(found), ", ".join(found) if found else
          "not listed here. Are you on Falcon? (Clusters menu -> Falcon shell)")
except Exception as e:  # not on ARC (e.g. testing elsewhere)
    check("ARC vLLM module", False, f"could not check ({type(e).__name__})")

# 6. Folders
for folder in ["outputs/logs", "outputs/smoke", "results", "reference"]:
    os.makedirs(os.path.join(HERE, folder), exist_ok=True)
check("output folders", True)

print("\nAll checks passed. Next: bash tts.sh smoke" if ok else "\nFix the PROBLEM lines above, then run: bash tts.sh check")
