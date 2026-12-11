# Agentic TRL Classification

This approach uses an LLM-based classifier and verifier
to predict the current Technology Readiness Level (TRL)
of NASA projects.

The classifier makes an initial TRL prediction based on
the project description. The verifier evaluates the initial
prediction and can dynamically retrieve TRL definitions
and additional project outcome details through tool calls.

## Implementation Files

All implementation files are located in the `agentic/` directory.

- `classifier.py`: Initial TRL classification.
- `verifier.py`: Verification and revision of the initial prediction.
- `tools.py`: Tool definitions and implementations.
- `trl_prompts.py`: TRL definitions.
- `get_project_details.py`: Retrieval of project outcomes
  through the NASA TechPort API.
- `connectOpenAI.py`: Connection to the LLM API.
- `evaluation_agentic.py`: Evaluation pipeline.
- `error_analysis.py`: Quantitative error analysis.

## Setup

From the repository root, run:

```bash
cd agentic
pip install -r requirements.txt
cp .env.example .env
```

Populate the `.env` file with the following environment variables:

- `OPENAI_API_KEY`: LLM API key.
- `OPENAI_API_BASE_URL`: https://llm-api.arc.vt.edu/api/v1
- `OPENAI_API_MODEL`: gpt-oss-120b
- `NASA_TECHPORT_API_KEY`: NASA TechPort API token.

The experiments used the GPT-OSS-120B model hosted on
Virginia Tech ARC. Access to a compatible LLM endpoint
supporting function calling and the NASA TechPort API
is required to run the full implementation.

## Dataset

The shared dataset splits are located in `data/splits/`.

- `validation.jsonl`: 234 projects.
- `test.jsonl`: 235 projects.

The masked project descriptions (`text_masked`) are used
as input, and the reference TRL labels are used for evaluation.

## Running the Evaluation

From the `agentic/` directory, run:

```bash
python evaluation_agentic.py
```

The script evaluates the test set and saves predictions
to `results/agentic_results_new.csv` without overwriting
the original experimental results.

To evaluate the validation set instead, change the input
path in `evaluation_agentic.py` to
`../data/splits/validation.jsonl`.

## Experimental Results

The original experimental results are included in the
`agentic/results/` directory:

- `agentic_results.csv`: Validation set results.
- `agentic_results_test.csv`: Original test set results.
- `agentic_results_test_2.csv`: Additional exploratory test run.

Each CSV contains the following columns:

- `project_id`: NASA TechPort project ID.
- `actual`: Reference TRL label.
- `classifier_trl`: Initial classifier prediction.
- `verifier_trl`: Prediction after verification.

## Error Analysis

From the `agentic/` directory, run:

```bash
python error_analysis.py
```

This script analyzes changes in prediction errors after
verification, prediction direction, mean predicted TRLs,
and per-TRL performance on the original test results.

The saved quantitative error analysis output is available
in `agentic/results/error_analysis_results.txt`.

The error analysis can be performed using the saved results
without access to the LLM or NASA TechPort APIs.

## Experimental Logs

The `logs/` directory contains:

- `validation_run.txt`: Validation experiment logs.
- `test_run.txt`: Original test experiment logs.
- `exploratory_test_run_2.txt`: Additional exploratory experiment logs.
- `projects_in_paper.txt`: Selected examples discussed in the paper.

These logs contain saved model responses, verifier reasoning,
and tool calls used to support the qualitative error analysis.

The exploratory test run used a modified verifier prompt
encouraging additional evidence retrieval. The current
implementation contains the original verifier prompt.

## Limitations

Project descriptions and supplementary outcome details
may contain incomplete information.

The outcome retrieval implementation does not aggregate
all available outcome entries.

Because the approach uses LLM inference and live API
retrieval, repeated experiments may produce different results.

## AI Disclosure

This README was generated with the assistance of ChatGPT
to provide clear setup instructions and documentation
for running the implementation.