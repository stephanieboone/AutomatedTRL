# Agentic TRL Classification

This approach uses an LLM-based classifier and verifier
to predict the current Technology Readiness Level (TRL)
of NASA projects.

The classifier makes an initial TRL prediction based on
the project description. The verifier evaluates the initial
prediction and can dynamically retrieve TRL definitions
and additional project outcome details through tool calls.

## Implementation Files

- classifier.py: Initial TRL classification.
- verifier.py: Verification and revision of the initial prediction.
- tools.py: Tool definitions and implementations.
- trl_prompts.py: TRL definitions.
- get_project_details.py: Retrieval of project outcomes
  through the NASA TechPort API.
- connectOpenAI.py: Connection to the LLM API.
- evaluation_agentic.py: Evaluation pipeline.
- error_analysis.py: Quantitative error analysis.

## Setup

Run the following commands from the agentic directory:

```bash
pip install -r requirements.txt
cp .env.example .env
```

Populate the .env file with the following environment variables:

- OPENAI_API_KEY: LLM API key.
- OPENAI_API_BASE_URL: [LLM API endpoint.](https://llm-api.arc.vt.edu/api/v1)
- OPENAI_API_MODEL: gpt-oss-120b
- NASA_TECHPORT_API_KEY: NASA TechPort API token.

The experiments used an LLM hosted on Virginia Tech ARC.
Access to a compatible endpoint supporting function calling
is required.

## Dataset

The evaluation uses the shared dataset splits located
in ../data/splits/.

The masked project descriptions (text_masked) are used
as input, and the reference TRL labels are used for evaluation.

## Running the Evaluation

From the agentic directory, run:

```bash
python evaluation_agentic.py
```

The script evaluates the test set and saves predictions
to results/agentic_results_new.csv.

To evaluate the validation set instead, change the input
path in evaluation_agentic.py to
../data/splits/validation.jsonl.

## Experimental Results

The original experimental results are included:

- results/agentic_results.csv: Validation set results.
- results/agentic_results_test.csv: Test set results.
- results/agentic_results_test_2.csv: Additional exploratory test run.

Each CSV contains the project ID, reference TRL,
classifier prediction, and verifier prediction.

## Error Analysis

```bash
python error_analysis.py
```

This script analyzes changes in prediction errors after
verification, prediction direction, mean predicted TRLs,
and per-TRL performance on the original test results.

## Limitations

Project descriptions and supplementary outcome details
may contain incomplete information.

The outcome retrieval implementation does not aggregate
all available outcome entries.

Because the approach uses LLM inference and live API
retrieval, repeated experiments may produce different results.

## Experimental Logs

The logs/ directory contains:

- validation_run.txt: Validation experiment logs.
- test_run.txt: Original test experiment logs.
- exploratory_test_run_2.txt: Additional exploratory experiment logs.
- projects_in_paper.txt: Selected examples discussed in the paper.

The results/error_analysis_results.txt file contains
the quantitative error analysis output.

The exploratory test run used a modified verifier prompt
encouraging additional evidence retrieval.

## AI Disclosure

This README was generated with the assistance of ChatGPT
to provide clear setup instructions and documentation
for running the implementation.
