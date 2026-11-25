"""Make sure the three models are available. Run by `bash tts.sh setup`.

For each model: if ARC already has a shared copy in /common/data/models, use
it; otherwise download it once from Hugging Face into ~/trl_models/.
"""
import os
import shutil

from common import MODELS, MY_MODELS_DIR, resolve_model

os.makedirs(MY_MODELS_DIR, exist_ok=True)
for key, info in MODELS.items():
    path, where = resolve_model(key)
    if path:
        print(f"[OK] {key}: {where} -> {path}")
        continue
    from huggingface_hub import snapshot_download
    target = os.path.join(MY_MODELS_DIR, info["hf"].split("/")[1])
    print(f"[..] {key}: not on ARC's shared list, downloading {info['hf']} to {target} (a few minutes)...",
          flush=True)
    free_gb = shutil.disk_usage(os.path.expanduser("~")).free / 1e9
    print(f"     free space reported for your home folder: {free_gb:,.0f} GB", flush=True)
    snapshot_download(repo_id=info["hf"], local_dir=target,
                      allow_patterns=["*.json", "*.safetensors", "*.txt", "*.model", "*.jinja", "*.py"])
    path, where = resolve_model(key)
    print(f"[OK] {key}: {where} -> {path}" if path else f"[PROBLEM] {key}: download did not complete")
