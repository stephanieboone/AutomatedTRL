# Test-time scaling (TTS) for NASA TRL classification

Part of the CS 5624 team project (owner: Palash).

**Question:** how much does extra answer-time compute improve TRL classification, per token spent?

- **Models:** Qwen3-4B, Qwen3-8B, SmolLM3-3B (the team's models), run with vLLM on ARC (one L40S GPU per model).
- **Thinking budget:** each model with thinking off vs. on (`enable_thinking` in the chat template).
- **Self-consistency:** 8 answers per project; k = 1, 3, 5, 7 are scored by majority vote and by median.
- **Adaptive sampling:** 3 answers, up to 7 only when the first 3 disagree.
- **Prompt:** the team's `build_prompt.py` ("chat" format) with `summary` guidance from `trl_def.py`
  (unchanged copies in `team_files/`). Sampling settings follow each model card.
- **Data:** the team's `data/splits/test.jsonl` (235 projects; label = current TRL). Pilot on `validation.jsonl`.

## Rerun (on ARC, from this folder)

```bash
bash tts.sh setup     # once: analysis environment + model files
bash tts.sh check
bash tts.sh full      # 3 GPU jobs, one per model
bash tts.sh status
bash tts.sh results test
```

Results: `results/test/summary.csv` (all settings and metrics: macro-F1, accuracy, within-one, MAE, QWK,
tokens per project, 95% bootstrap interval), `diagnostics.csv`, `predictions_<run>.csv`,
`f1_vs_tokens.png` (main figure), `confusion_best.png`.

## Files

| File | Purpose |
|---|---|
| `tts.sh`, `config.sh` | One entry point for setup, checks, jobs, results; settings |
| `common.py` | Data, team prompt, model list and sampling settings, answer parsing |
| `run_vllm.py` | Generates k answers per project for one model (GPU job) |
| `slurm/run_model.sbatch` | The GPU job (thinking off, then on) |
| `analyze.py` | Metrics, k-subsampling, adaptive sampling, figures |
| `check_setup.py`, `get_models.py` | Pre-flight checks; model files from `/common/data/models` or Hugging Face |
| `team_files/` | Unchanged copies of the team's `build_prompt.py` and `trl_def.py` |
| `reference/` | Teammates' test predictions (`project_id,method,pred_trl`), drawn as reference lines |
| `notes/log.md` | Lab notebook |
