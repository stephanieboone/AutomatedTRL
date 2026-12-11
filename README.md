# Toward Automated Technology Readiness Assessment

CS 5624 — Natural Language Processing  
Virginia Tech, Fall 2026

## Project Overview

This project investigates the use of language models
to automate Technology Readiness Level (TRL)
classification of NASA technology projects using
data from NASA TechPort.

Technology Readiness Levels range from 1 to 9
and represent different stages of technology
development and maturity.

We investigate baseline prompting, model fine-tuning,
test-time scaling, and agentic classification
and verification.

## Repository Organization

The repository is organized into separate branches
to maintain independent experimental implementations.

| Branch | Description |
| --- | --- |
| [main](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/main) | Preliminary experiments and initial dataset preparation |
| [codex/trl-data-splits](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/codex/trl-data-splits) | Shared dataset splits |
| [tts-palash](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/tts-palash) | Test-time scaling experiments |
| [agentic-trl](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/agentic-trl) | Agentic classifier-verifier experiments |

Detailed implementation and execution instructions
are provided in the corresponding experimental branches.

## Dataset

The dataset was collected from
[NASA TechPort](https://techport.nasa.gov/).

Project titles, descriptions, and anticipated benefits
are used as model inputs. The current TRL recorded
in TechPort is used as the reference label.

The shared dataset contains 2,342 projects.

| Split | Projects | File |
| --- | ---: | --- |
| Training | 1,873 | [train.jsonl](https://github.com/stephanieboone/ModelSuitability_VSCode/blob/codex/trl-data-splits/data/splits/train.jsonl) |
| Validation | 234 | [validation.jsonl](https://github.com/stephanieboone/ModelSuitability_VSCode/blob/codex/trl-data-splits/data/splits/validation.jsonl) |
| Test | 235 | [test.jsonl](https://github.com/stephanieboone/ModelSuitability_VSCode/blob/codex/trl-data-splits/data/splits/test.jsonl) |

Each dataset record contains:

- `project_id`: NASA TechPort project identifier.
- `text`: Project text.
- `text_masked`: Project text with TRL masking applied.
- `label`: Reference current TRL.
- `has_explicit_trl`: Indicator for explicit TRL references.

The dataset splits contain no overlapping project IDs.

## Experimental Approaches

### Baseline Prompting

The baseline experiments investigate the ability of
language models to predict TRLs using different
prompting configurations.

### Model Fine-Tuning

The fine-tuning experiments investigate supervised
fine-tuning (SFT), direct preference optimization
(DPO), and group relative policy optimization
(GRPO) for TRL classification.

### Test-Time Scaling

The test-time scaling experiments investigate whether
additional inference-time computation improves
TRL classification performance.

The experiments use Qwen3-4B, Qwen3-8B, and
SmolLM3-3B with thinking enabled and disabled.

Self-consistency using majority voting and median
aggregation, as well as adaptive sampling, are evaluated.

Experiments were conducted using vLLM on Virginia
Tech ARC with one NVIDIA L40S GPU per model.

Resources:

- [Implementation](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/tts-palash/tts)
- [Setup and execution instructions](https://github.com/stephanieboone/ModelSuitability_VSCode/blob/tts-palash/tts/README.md)
- [Test set results](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/tts-palash/tts/results/test)
- [Validation pilot results](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/tts-palash/tts/results/validation)
- [Test set summary](https://github.com/stephanieboone/ModelSuitability_VSCode/blob/tts-palash/tts/results/test/summary.csv)

### Agentic Classification and Verification

The agentic approach uses an LLM-based classifier
to generate an initial TRL prediction and a verifier
to evaluate and potentially revise that prediction.

The verifier can dynamically retrieve TRL definitions
and supplementary project outcome details using
function calls.

The experiments use GPT-OSS-120B hosted on
Virginia Tech ARC.

Resources:

- [Implementation](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/agentic-trl/agentic)
- [Setup and execution instructions](https://github.com/stephanieboone/ModelSuitability_VSCode/blob/agentic-trl/README.md)
- [Experimental results](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/agentic-trl/agentic/results)
- [Experimental logs](https://github.com/stephanieboone/ModelSuitability_VSCode/tree/agentic-trl/logs)
- [Quantitative error analysis](https://github.com/stephanieboone/ModelSuitability_VSCode/blob/agentic-trl/agentic/results/error_analysis_results.txt)
- [Examples discussed in the paper](https://github.com/stephanieboone/ModelSuitability_VSCode/blob/agentic-trl/logs/projects_in_paper.txt)

## Main Branch Files

The main branch contains preliminary data collection,
dataset preparation, and ModernBERT exploration.

### Implementation Files

- `Get_TechPort.py`: Initial project data collection
  using the NASA TechPort API.
- `create_dataset.py`: Dataset cleaning, HTML removal,
  TRL masking, and encoding correction.
- `inspect_df.py`: Exploratory inspection of TRL values.
- `trl_prompts.py`: TRL summaries and detailed definitions.
- `experiment_testing.py`: Preliminary ModernBERT
  zero-shot classification and sentence-level
  occlusion experiments.

### Data Files

- `techport_projects.json`: TechPort project records.
- `techport_dataset.json`: Saved TechPort dataset.
- `techport_df.pkl`: Project data stored as a DataFrame.
- `techport_model_dataset.pkl`: Processed dataset
  for preliminary experiments.

### Preliminary Results

- `modernbert_inference.pkl`: ModernBERT inference results.
- `modernbert_occlusion.pkl`: Sentence-level occlusion results.

These files represent preliminary experiments rather
than the complete final experimental dataset and results.

## Running the Experiments

Clone the repository:

```bash
git clone https://github.com/stephanieboone/ModelSuitability_VSCode.git
cd ModelSuitability_VSCode
```

### Agentic Classification and Verification

```bash
git switch agentic-trl
cd agentic
```

Follow the README in the agentic-trl branch for
dependency installation, API configuration,
evaluation, and error analysis.

The required validation and test datasets are
included in this branch.

### Test-Time Scaling

From the repository root:

```bash
git switch tts-palash
git restore --source origin/codex/trl-data-splits -- data/splits/
cd tts
```

The dataset restoration command retrieves the
shared dataset splits required by the implementation.

On Virginia Tech ARC, run:

```bash
bash tts.sh setup
bash tts.sh check
bash tts.sh full
bash tts.sh status
```

After the GPU jobs finish, generate the results:

```bash
bash tts.sh results test
```

An ARC allocation and access to the required GPU
and vLLM environment are needed to rerun these
experiments.

### Shared Dataset

To access the shared dataset independently:

```bash
git switch codex/trl-data-splits
```

The datasets are located in `data/splits/`.

## Evaluation

Evaluation metrics used across the project include:

- Exact-match accuracy
- Within-one accuracy
- Mean absolute error (MAE)
- Macro-F1 score
- Quadratic weighted kappa (QWK)

The test-time scaling experiments also examine
inference token usage.

Detailed results, methodology, and error analysis
are presented in the accompanying project report.

## Limitations

NASA project descriptions may contain incomplete
information about completed development milestones.

The available project descriptions and supplementary
information may not always provide sufficient evidence
to independently determine the reference TRL.

Experiments involving language model inference and
live API retrieval may produce different results
when repeated.

## Contributors

- Stephanie Boone
- Gia Subedi
- Palash Saha
- Sanchit Kabra

## AI Disclosure

This README was generated with the assistance of ChatGPT
to organize repository documentation and provide clear
navigation and setup instructions.
