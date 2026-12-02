Put teammates' TEST-set predictions here, one CSV per model, with exactly these columns:

project_id,method,pred_trl
9553,Qwen3-4B fine-tuned,4

project_id must match data/splits/test.jsonl. `bash tts.sh results test` scores each
file on the same projects and draws it as a gray line on the main figure.
