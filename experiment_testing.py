

#%%
### Read in Dataset
import pandas as pd

model_dataset = pd.read_pickle("techport_model_dataset.pkl")

print(model_dataset.shape)
print(model_dataset.columns.tolist())

## read in TRL definitions

# NASA's short TRL summaries
from trl_prompts import trl_summary

trl_labels = [
    trl_summary[level]
    for level in range(1, 10)
]

# TRL summary + description
from trl_prompts import trl_discription

expanded_labels = [
    " ".join(
        (trl_discription[level]["summary"] + " " +
         trl_discription[level]["discussion"]).split()
    )
    for level in range(1, 10)
]

#%% ###########TESTING PRETRAINED MODEL ##########
## LOAD MODEL
from transformers import pipeline

modernbert = pipeline(
    "zero-shot-classification",
    model="MoritzLaurer/ModernBERT-base-zeroshot-v2.0",
    device=0
)

# Disable automatic compilation to avoid potential PyTorch/CUDA compatibility issues.
modernbert.model.config.reference_compile = False

print("ModernBERT loaded!")

# check max # tokens 
print("Tokenizer limit:", modernbert.tokenizer.model_max_length)  # current limit
print("Model position limit:", modernbert.model.config.max_position_embeddings) # max limit


#%% #update the context limit to the max
modernbert.tokenizer.model_max_length = 8192

#%%
print("Updated tokenizer limit:", modernbert.tokenizer.model_max_length)

for level in range(1, 10):
    tokens = modernbert.tokenizer(
        project_text,
        f"This technology's readiness level is characterized by {expanded_labels[level-1]}.",
        truncation=False
    )

    print(f"TRL {level}: {len(tokens['input_ids'])} tokens")



#%% # check token limit against the size of the expanded label prompt
print("Updated tokenizer limit:", modernbert.tokenizer.model_max_length)

for level in range(1, 10):
    tokens = modernbert.tokenizer(
        project_text,
        f"This technology's readiness level is characterized by {expanded_labels[level-1]}.",
        truncation=False
    )

    print(f"TRL {level}: {len(tokens['input_ids'])} tokens")


#%% # test on prompt guidance impact

# Summary only
modern_summary = modernbert(
    project_text,
    candidate_labels=trl_labels,
    hypothesis_template="This technology's readiness level is characterized by {}.",
    multi_label=False
)

# Summary + discussion
modern_expanded = modernbert(
    project_text,
    candidate_labels=expanded_labels,
    hypothesis_template="This technology's readiness level is characterized by {}.",
    multi_label=False
)

# Compare predictions
for name, result, labels in [
    ("Summary", modern_summary, trl_labels),
    ("Expanded", modern_expanded, expanded_labels)
]:
    print(f"\n{name} guidance:")
    for label, score in zip(result["labels"], result["scores"]):
        level = labels.index(label) + 1
        print(f"TRL {level}: {score:.3f}")

print("\nNASA reference:", model_dataset.iloc[0]["reference_trl"])



################################ experimenting #####################
# %% test what sentences influenced it via loop
import re
import pandas as pd
from tqdm.auto import tqdm

guidance_conditions = {
    "summary": trl_labels,
    "expanded": expanded_labels
}

results = []
occlusion_results = []

hypothesis = "This technology's readiness level is characterized by {}."


def get_scores(text, labels):
    output = modernbert(
        text,
        candidate_labels=labels,
        hypothesis_template=hypothesis,
        multi_label=False
    )

    return {
        labels.index(label) + 1: score
        for label, score in zip(output["labels"], output["scores"])
    }

# limited it to just the first project for time
for _, project in tqdm(model_dataset.head(1).iterrows(), total=len(model_dataset)):

    project_id = project["projectId"]
    project_text = project["model_text"]
    reference_trl = int(project["reference_trl"])

    # Split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', project_text)

    for condition, labels in guidance_conditions.items():

        # Baseline inference
        baseline_scores = get_scores(project_text, labels)
        predicted_trl = max(baseline_scores, key=baseline_scores.get)

        results.append({
            "projectId": project_id,
            "guidance": condition,
            "reference_trl": reference_trl,
            "predicted_trl": predicted_trl,
            "correct": predicted_trl == reference_trl,
            **{f"TRL_{level}_score": baseline_scores[level]
               for level in range(1, 10)}
        })

        # Sentence-level occlusion
        for sentence_id, sentence in enumerate(sentences):

            modified_text = " ".join(
                s for i, s in enumerate(sentences)
                if i != sentence_id
            )

            modified_scores = get_scores(modified_text, labels)

            for level in range(1, 10):
                occlusion_results.append({
                    "projectId": project_id,
                    "guidance": condition,
                    "sentence_id": sentence_id,
                    "sentence": sentence,
                    "trl": level,
                    "baseline_score": baseline_scores[level],
                    "occluded_score": modified_scores[level],
                    "score_change": (
                        baseline_scores[level] - modified_scores[level]
                    )
                })


# Save results
inference_df = pd.DataFrame(results)
occlusion_df = pd.DataFrame(occlusion_results)

inference_df.to_pickle("modernbert_inference.pkl")
occlusion_df.to_pickle("modernbert_occlusion.pkl")

print("Inference results:", inference_df.shape)
print("Occlusion results:", occlusion_df.shape)

## View score change across sentences
project_id = model_dataset.iloc[0]["projectId"]

example = occlusion_df[
    (occlusion_df["projectId"] == project_id) &
    (occlusion_df["guidance"] == "summary") &
    (occlusion_df["trl"] == 6)
]

example = example.sort_values("score_change", ascending=False)

print(example[["sentence", "score_change"]].head(10).to_string(index=False))
# %%
example_trl5 = occlusion_df[
    (occlusion_df["projectId"] == project_id) &
    (occlusion_df["guidance"] == "summary") &
    (occlusion_df["trl"] == 5)
].sort_values("score_change", ascending=False)

print(example_trl5[["sentence", "score_change"]].to_string(index=False))
