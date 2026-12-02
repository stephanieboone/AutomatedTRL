"""Run one model with vLLM on a GPU node: k answers per project.

Started by slurm/run_model.sbatch (via `bash tts.sh smoke|pilot|full`).
You normally don't run this file yourself.

    python run_vllm.py --model qwen3-4b --thinking on --split test --k 8

Answers are saved in chunks as they finish. If a job stops early, submit it
again: projects already saved are skipped.
"""
import argparse
import json

from vllm import LLM, SamplingParams

from common import (DEFAULT_GUIDANCE, GUIDANCE_CHOICES, MODELS, SPLITS, already_done, build_messages,
                    load_split, output_path, parse_trl, resolve_model, run_name)

ap = argparse.ArgumentParser()
ap.add_argument("--model", choices=MODELS, required=True)
ap.add_argument("--thinking", choices=["on", "off"], required=True)
ap.add_argument("--split", choices=SPLITS, default="test")
ap.add_argument("--guidance", choices=GUIDANCE_CHOICES, default=DEFAULT_GUIDANCE)
ap.add_argument("--k", type=int, default=8, help="answers per project")
ap.add_argument("--limit", type=int, default=None, help="only the first N projects")
ap.add_argument("--max-tokens", type=int, default=None, help="default: 16000 thinking on, 64 thinking off")
ap.add_argument("--max-model-len", type=int, default=20480)
ap.add_argument("--chunk", type=int, default=40, help="projects per save")
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--smoke", action="store_true", help="test run: saved to outputs/smoke/, ignored by the analysis")
args = ap.parse_args()

thinking = args.thinking == "on"
name = run_name(args.model, thinking, args.guidance)
out_path = output_path(args.split, name, smoke=args.smoke)

model_path, where = resolve_model(args.model)
if model_path is None:
    raise SystemExit(f"Model files for {args.model} not found. Run: bash tts.sh setup")

settings = MODELS[args.model]["think" if thinking else "nothink"]
sp = SamplingParams(n=args.k, max_tokens=args.max_tokens or (16000 if thinking else 512),
                    seed=args.seed, **settings)

rows = load_split(args.split, args.limit)
done = already_done(out_path, args.k)
rows = [r for r in rows if r["project_id"] not in done]
print(f"{args.model} | thinking {args.thinking} | {args.split} | guidance={args.guidance} | "
      f"k={args.k} | {len(rows)} projects to run ({len(done)} already saved)\n"
      f"model files: {model_path} ({where})\noutput: {out_path}", flush=True)
if not rows:
    print("Nothing to do.")
    raise SystemExit(0)

llm = LLM(model=model_path, max_model_len=args.max_model_len, gpu_memory_utilization=0.90, seed=args.seed)

for start in range(0, len(rows), args.chunk):
    chunk = rows[start:start + args.chunk]
    outputs = llm.chat([build_messages(r["text"], args.guidance) for r in chunk], sp,
                       chat_template_kwargs={"enable_thinking": thinking}, use_tqdm=True)
    with open(out_path, "a", encoding="utf-8") as f:
        for row, out in zip(chunk, outputs):
            for s, c in enumerate(out.outputs):
                f.write(json.dumps({
                    "project_id": row["project_id"], "true_trl": row["label"], "model": args.model,
                    "thinking": args.thinking, "guidance": args.guidance, "sample": s,
                    "text": c.text, "pred_trl": parse_trl(c.text, thinking=thinking),
                    "out_tokens": len(c.token_ids), "in_tokens": len(out.prompt_token_ids),
                    "finish_reason": c.finish_reason,
                }) + "\n")
    print(f"  {min(start + args.chunk, len(rows))}/{len(rows)} projects saved", flush=True)

print("Done.")
