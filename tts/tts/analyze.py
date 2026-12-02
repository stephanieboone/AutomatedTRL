"""Turn saved answers into the results tables and figures.

    python analyze.py --split test        (or: bash tts.sh results test)

Reads every outputs/<split>/*.jsonl (one file per run) and scores it
against the true labels in data/splits/<split>.jsonl. With NO new model calls
it computes, for each run:
  - k = 1, 3, 5, 7 answers per project (averaged over 20 random draws)
  - two ways to combine answers: majority vote and median
  - adaptive sampling: 3 answers, and up to 7 only if those 3 disagree
Teammates' predictions (CSV: project_id, method, pred_trl) placed in
reference/ are scored on the same projects and drawn as dashed lines.

Writes to results/<split>/:
  summary.csv            one row per setting, all metrics + 95% interval
  diagnostics.csv        cut-off and unreadable answers per run
  predictions_<run>.csv  final per-project prediction (median of all answers)
  f1_vs_tokens.png       main figure
  confusion_best.png     confusion matrix of the best setting
"""
import argparse
import glob
import json
import os
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.metrics import ConfusionMatrixDisplay  # noqa: E402

from common import HERE, MODELS, OUTPUT_DIR, RESULTS_DIR, SPLITS, load_split, parse_trl  # noqa: E402

K_VALUES = [1, 3, 5, 7]
N_DRAWS = 20          # random draws per k, to average out luck
N_BOOT = 1000         # bootstrap resamples for the 95% interval
FALLBACK_TRL = 4      # used only if NO answer of a project could be read (the most common level)
RNG = np.random.default_rng(0)


# ------------------------------------------------------------- metrics
LEVELS = np.arange(1, 10)


def _confusion(y, p):
    return np.bincount((np.asarray(y) - 1) * 9 + (np.asarray(p) - 1), minlength=81).reshape(9, 9)


def metrics(y, p):
    """macro-F1 (over levels present in y), accuracy, within-one, MAE, quadratic weighted kappa."""
    y, p = np.asarray(y, dtype=int), np.asarray(p, dtype=int)
    cm = _confusion(y, p).astype(float)
    tp, true_n, pred_n = np.diag(cm), cm.sum(1), cm.sum(0)
    present = true_n > 0
    denom = true_n + pred_n
    f1 = np.where(denom > 0, 2 * tp / np.where(denom > 0, denom, 1), 0.0)
    n = cm.sum()
    w = (LEVELS[:, None] - LEVELS[None, :]) ** 2 / 64.0
    expected = np.outer(true_n, pred_n) / n
    qwk = 1 - (w * cm).sum() / (w * expected).sum() if (w * expected).sum() > 0 else 0.0
    return {"macro_f1": float(f1[present].mean()), "accuracy": float(np.mean(y == p)),
            "within_one": float(np.mean(np.abs(y - p) <= 1)), "mae": float(np.mean(np.abs(y - p))),
            "qwk": float(qwk)}


def bootstrap_ci(y, p):
    y, p = np.asarray(y), np.asarray(p)
    n = len(y)
    vals = [metrics(y[i], p[i])["macro_f1"] for i in (RNG.integers(0, n, n) for _ in range(N_BOOT))]
    return np.percentile(vals, [2.5, 97.5])


# ---------------------------------------------------------- combining
def round_half_up(x):
    return int(np.floor(x + 0.5))


def agg_median(preds):
    preds = [p for p in preds if p is not None]
    return round_half_up(np.median(preds)) if preds else FALLBACK_TRL


def agg_vote(preds):
    preds = [p for p in preds if p is not None]
    if not preds:
        return FALLBACK_TRL
    counts = Counter(preds)
    top = max(counts.values())
    return round_half_up(np.median([lvl for lvl, c in counts.items() if c == top]))  # tie -> middle


AGGREGATORS = {"vote": agg_vote, "median": agg_median}


# ---------------------------------------------------------- loading
def load_runs(split, truth):
    runs = {}
    for path in sorted(glob.glob(os.path.join(OUTPUT_DIR, split, "*.jsonl"))):
        recs = []
        for line in open(path, encoding="utf-8"):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if r.get("error") is None:
                if "text" in r:   # re-read every saved answer with the current answer reader
                    r["pred_trl"] = parse_trl(r["text"], thinking=(r.get("thinking") == "on"))
                recs.append(r)
        if not recs:
            continue
        df = pd.DataFrame(recs)
        df["project_id"] = df["project_id"].astype(str)
        df = df[df["project_id"].isin(truth)].drop_duplicates(["project_id", "sample"])
        if len(df):
            runs[os.path.splitext(os.path.basename(path))[0]] = df.sort_values(["project_id", "sample"])
    return runs


def per_project(df):
    """project_id -> ([answers], [tokens]) in sample order."""
    out = {}
    for pid, g in df.groupby("project_id"):
        preds = [None if pd.isna(x) else int(x) for x in g["pred_trl"]]
        toks = [0 if pd.isna(t) else int(t) for t in g["out_tokens"]]
        out[pid] = (preds, toks)
    return out


# ---------------------------------------------------------- analysis
def evaluate_run(run, df, truth):
    proj = per_project(df)
    pids = sorted(proj)
    k_max = min(len(proj[p][0]) for p in pids)
    y = [truth[p] for p in pids]
    rows, preds_by_config = [], {}

    for k in [k for k in K_VALUES if k <= k_max]:
        for agg_name, agg in AGGREGATORS.items():
            if k == 1 and agg_name == "median":
                continue  # same as vote when there is one answer
            draws, toks, first = [], [], None
            for d in range(N_DRAWS):
                preds, tok = [], []
                for p in pids:
                    ps, ts = proj[p]
                    idx = RNG.choice(len(ps), size=k, replace=False)
                    preds.append(agg([ps[i] for i in idx]))
                    tok.append(sum(ts[i] for i in idx))
                draws.append(metrics(y, preds))
                toks.append(np.mean(tok))
                first = first or preds
            config = "k=1" if k == 1 else f"k={k} {agg_name}"
            lo, hi = bootstrap_ci(y, first)
            rows.append({"run": run, "config": config, "k": k, "combine": "-" if k == 1 else agg_name,
                         **{m: np.mean([d_[m] for d_ in draws]) for m in draws[0]},
                         "macro_f1_ci_low": lo, "macro_f1_ci_high": hi,
                         "tokens_per_project": np.mean(toks)})
            preds_by_config[config] = first

    if k_max >= 5:   # adaptive: 3 answers, up to 7 if they disagree
        k_hi = min(7, k_max)
        preds, tok, escalated = [], [], 0
        for p in pids:
            ps, ts = proj[p]
            order = RNG.permutation(len(ps))
            first3 = [ps[i] for i in order[:3]]
            agree = None not in first3 and len(set(first3)) == 1
            used = order[:3] if agree else order[:k_hi]
            escalated += not agree
            preds.append(agg_median([ps[i] for i in used]))
            tok.append(sum(ts[i] for i in used))
        config = f"adaptive 3->{k_hi}"
        lo, hi = bootstrap_ci(y, preds)
        rows.append({"run": run, "config": config, "k": None, "combine": "median", **metrics(y, preds),
                     "macro_f1_ci_low": lo, "macro_f1_ci_high": hi, "tokens_per_project": np.mean(tok),
                     "share_escalated": escalated / len(pids)})
        preds_by_config[config] = preds

    # Final per-project prediction for this run: median of ALL its answers.
    final = pd.DataFrame({"project_id": pids, "true_trl": y,
                          "pred_trl": [agg_median(proj[p][0]) for p in pids],
                          "answers": [" ".join("-" if a is None else str(a) for a in proj[p][0]) for p in pids]})

    diag = {"run": run, "projects": len(pids), "answers_per_project": k_max,
            "unreadable_rate": float(df["pred_trl"].isna().mean()),
            "cut_off_rate": float((df["finish_reason"] == "length").mean()),
            "mean_tokens_per_answer": float(df["out_tokens"].mean()),
            }
    return rows, preds_by_config, y, pids, diag, final


def load_references(truth):
    """Teammates' CSVs (project_id, method, pred_trl), scored on the same projects."""
    refs = []
    for path in glob.glob(os.path.join(HERE, "reference", "*.csv")):
        r = pd.read_csv(path, dtype={"project_id": str})
        r = r[r["project_id"].isin(truth)]
        for method, g in r.groupby("method"):
            y = [truth[p] for p in g["project_id"]]
            refs.append({"method": method, "n": len(g), **metrics(y, g["pred_trl"].astype(int))})
    return refs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=SPLITS, default="test")
    args = ap.parse_args()

    truth = {r["project_id"]: r["label"] for r in load_split(args.split)}
    runs = load_runs(args.split, truth)
    if not runs:
        raise SystemExit(f"No saved answers in outputs/{args.split}/ yet.")
    res_dir = os.path.join(RESULTS_DIR, args.split)
    os.makedirs(res_dir, exist_ok=True)

    all_rows, diags, best = [], [], None
    for run, df in runs.items():
        rows, preds, y, pids, diag, final = evaluate_run(run, df, truth)
        all_rows += rows
        diags.append(diag)
        final.to_csv(os.path.join(res_dir, f"predictions_{run}.csv"), index=False)
        for r in rows:
            if best is None or r["macro_f1"] > best[0]["macro_f1"]:
                best = (r, y, preds[r["config"]])

    refs = load_references(truth)
    summary = pd.DataFrame(all_rows)
    summary.to_csv(os.path.join(res_dir, "summary.csv"), index=False)
    pd.DataFrame(diags).to_csv(os.path.join(res_dir, "diagnostics.csv"), index=False)
    if refs:
        pd.DataFrame(refs).to_csv(os.path.join(res_dir, "reference_scores.csv"), index=False)

    pd.set_option("display.width", 220)
    print(f"\n=== {args.split}: {len(truth)} projects ===\n")
    print(summary[["run", "config", "macro_f1", "accuracy", "within_one", "qwk", "tokens_per_project"]]
          .round(3).to_string(index=False))
    for d in diags:
        if d["projects"] < len(truth):
            print(f"NOTE: {d['run']} has answers for only {d['projects']} of {len(truth)} projects "
                  f"(still running, or started with --limit). Its numbers are not final.")
    print("\nDiagnostics (check unreadable_rate and cut_off_rate):")
    print(pd.DataFrame(diags).round(3).to_string(index=False))
    if refs:
        print("\nTeammates' models on the same projects:")
        print(pd.DataFrame(refs).round(3).to_string(index=False))

    # Figure 1: macro-F1 vs tokens per project.
    fig, ax = plt.subplots(figsize=(8, 5.2))
    palette = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#ff7f0e", "#8c564b"]
    colors = {key: palette[i % len(palette)] for i, key in enumerate(MODELS)}
    for run, g in summary.groupby("run"):
        line = g[g["combine"].isin(["median", "-"]) & g["k"].notna()].sort_values("k")
        key = run.split("_")[0]
        h = ax.plot(line["tokens_per_project"].clip(lower=1), line["macro_f1"], marker="o", label=run,
                    color=colors.get(key), linestyle="--" if "think-off" in run else "-")[0]
        for _, r in line.iterrows():
            ax.annotate(f"k={int(r['k'])}", (max(r["tokens_per_project"], 1), r["macro_f1"]),
                        textcoords="offset points", xytext=(4, -10), fontsize=7)
        ad = g[g["config"].str.startswith("adaptive")]
        ax.scatter(ad["tokens_per_project"].clip(lower=1), ad["macro_f1"], marker="*", s=150,
                   color=h.get_color(), edgecolor="black", zorder=3)
    for r in refs:
        ax.axhline(r["macro_f1"], ls=":", color="gray", lw=1)
        ax.annotate(f"{r['method']} (n={r['n']})", xy=(0.01, r["macro_f1"]), xycoords=("axes fraction", "data"),
                    va="bottom", fontsize=8, color="gray")
    ax.set_xscale("log")
    ax.set_xlabel("Output tokens per project (log scale)")
    ax.set_ylabel("Macro-F1")
    ax.set_title(f"TRL classification ({args.split}): accuracy vs. test-time compute\n"
                 "solid: thinking on; dashed: thinking off; points: k answers (median); stars: adaptive;\n"
                 "gray lines: teammates' models", fontsize=9)
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(res_dir, "f1_vs_tokens.png"), dpi=200)

    # Figure 2: confusion matrix of the best setting.
    r, y, p = best
    fig, ax = plt.subplots(figsize=(6, 5.5))
    ConfusionMatrixDisplay.from_predictions(y, p, labels=list(range(1, 10)), ax=ax, colorbar=False)
    ax.set_title(f"Best: {r['run']} {r['config']} (macro-F1 {r['macro_f1']:.2f})", fontsize=9)
    ax.set_xlabel("Predicted TRL")
    ax.set_ylabel("NASA TRL (label)")
    fig.tight_layout()
    fig.savefig(os.path.join(res_dir, "confusion_best.png"), dpi=200)
    print(f"\nSaved tables and figures to {res_dir}")


if __name__ == "__main__":
    main()
