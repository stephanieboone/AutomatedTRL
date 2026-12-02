# Standardizing the prompt generation process to maintain consistency across models


def build_prompt(project_text, guidance, model_meta):

    prompt_format = model_meta["prompt_format"]

    # Basic and chat prompts
    if prompt_format in ["basic", "chat"]:

        if isinstance(guidance, str):
            formatted_guidance = guidance
        else:
            formatted_guidance = "\n".join(
            f"TRL {level}: {definition}"
            for level, definition in guidance.items()
        )

        prompt = f"""Classify the technology described in the project description using the provided Technology Readiness Level (TRL) definitions.

TRL Definitions:
{formatted_guidance}

Project Description:
{project_text}

Select the single TRL that most closely aligns with the maturity of the described technology.

Output format: A single integer from 1 to 9.
Do not include the term "TRL", explanations, or additional text."""
        
        # Structure the prompt using chat message roles.
        # The model-specific chat template will be applied during
        # inference because it depends on the model's tokenizer.
        if prompt_format == "chat":
            return [
                {"role": "user", "content": prompt}
            ]

        # Return the instruction string directly for basic prompts.
        else:
            return prompt

    # Premise-hypothesis prompts
    elif prompt_format == "premise_hypothesis":
        # if continuous guidance (such as narrative)
        if isinstance(guidance, str):  
            return {
                "premise": project_text,
                "candidate_labels": [
                    f"TRL {level}" for level in range(1, 10)
                ],
                "hypothesis_template": (
                    f"{guidance}\n\n"
                    "Based on these descriptions, the technology "
                    "readiness level of the project is {}."
                )
            }
        
        candidate_labels = [
            f"TRL {level}: {definition}"
            for level, definition in guidance.items()
        ]

        prompt = {
            "premise": project_text,
            "candidate_labels": candidate_labels,
            "hypothesis_template":
                "The technology readiness level (TRL) of the project most closely aligns with {}."
        }

        return prompt

    # Identify unsupported prompt formats.
    else:
        raise ValueError(f"Unsupported prompt format: {prompt_format}")