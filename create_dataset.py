### Clean & Create the Datasets


#%%
import pandas as pd
from bs4 import BeautifulSoup
import re

# Read in df from saved pickle
df = pd.read_pickle("techport_df.pkl")

# What columns do I want to extract from the TechPort Data?
columns = [
    "projectId",
    "title",
    "description",
    "benefits",
    "trlBegin",
    "trlCurrent",
    "trlEnd"
]

# Create a working df that houses only the columns I need for the dataset

working_df = df[columns].copy()

# Check for missing values
print("Count of Missing Values")
print(working_df.isnull().sum())

###################################################################################
############################## CLEANING ##############################
###################################################################################

### Remove HTML formatting
def clean_html(text):
    return BeautifulSoup(text, "html.parser").get_text(separator=" ", strip=True)

for col in ["title", "description", "benefits"]:
    working_df[col] = working_df[col].apply(clean_html)

# Remove extra whitespace
for col in ["title", "description", "benefits"]:
    working_df[col] = working_df[col].str.replace(r"\s+", " ", regex=True).str.strip()



### Mask TRL references in dataset
# There are sometimes references to TRL levels in the description and benefits
# Will redact these with [TRL] to not provide additional context to the model


# Identify location of TRL references first
def mask_trl(text):
    patterns = [
        r"(\bTRL\s+of\b.*?\bfrom\s+)\d+(\s+to\s+)\d+",
        r"\bTRL\s+from\s+\d+\s*(?:\([^)]*\))?\s+to\s+\d+\s*(?:\([^)]*\))?",
        r"\bTRL\s+of\s+\d+",
        r"\bTRL[-\s]*\d+(?:\s*[-–]\s*\d+)?"
    ]
    
    text = re.sub(
        r"(\bTRL\s+of\b[^.]*?\bfrom\s+)\d+(\s+to\s+)\d+",
        r"\g<1>[TRL]\g<2>[TRL]",
        text,
        flags=re.IGNORECASE
        )

    for pattern in patterns:
        text = re.sub(pattern, "[TRL]", text, flags=re.IGNORECASE)

    return text

# apply mask if we found references in the text
for col in ["title", "description", "benefits"]:
    working_df[col] = working_df[col].apply(mask_trl)

# test/view if they were removed
for col in ["title", "description", "benefits"]:
    for _, row in working_df.iterrows():
        if re.search(r"\bTRL\b", row[col], flags=re.IGNORECASE):
            #print(f"\nPROJECT ID: {row['projectId']}")
            #print(f"FIELD: {col}")

            for match in re.finditer(r"\bTRL\b", row[col], flags=re.IGNORECASE):
                start = max(0, match.start() - 40)
                end = min(len(row[col]), match.end() + 60)


# check for TRL references
pattern = r"\bTRL\s+(?:from|of)\s+\d+|\bTRL[-\s]*\d"

for col in ["title", "description", "benefits"]:
    matches = working_df[col].str.contains(
        pattern, case=False, regex=True
    )

    #print(f"\n{col}: {matches.sum()} matches")

    for text in working_df.loc[matches, col]:
        print(re.findall(pattern, text, flags=re.IGNORECASE))

# Flag if we didn't catch all TRL references in the text
pattern = r"\bTRL\s+(?:from|of)\s+\d+|\bTRL[-\s]*\d"

errors = []

for col in ["title", "description", "benefits"]:
    for _, row in working_df.iterrows():
        matches = re.findall(pattern, row[col], flags=re.IGNORECASE)

        if matches:
            errors.append((row["projectId"], col, matches))

if errors:
    print("TRL masking validation FAILED!")

    for project_id, col, matches in errors:
        print(f"Project {project_id}, {col}: {matches}")

    raise ValueError("Unmasked TRL references found. Stopping execution.")

else:
    print("TRL masking validation PASSED. Continuing...")


### non-ASCII Characters

# Check for non-ASCII Characters and Clean if needed
#problem_chars = ["\uf0e2", "\uf0d4", "�"]

def clean_encoding(text):
    # Correct incorrectly encoded symbols
    text = text.replace("\uf0e2", "®")
    text = text.replace("\uf0d4", "™")

    # Replace � surrounded by whitespace with an em dash
    text = re.sub(r"\s+�\s+", " — ", text)

    # Replace corrupted closing quotation marks
    text = re.sub(r"(?<=[A-Za-z0-9])�(?=\s|[.,;:!?])", "’", text)

    # Replace corrupted opening quotation marks
    text = re.sub(r"�(?=[A-Za-z0-9-]+[’'])", "‘", text)

    # Replace corrupted apostrophes
    text = re.sub(r"(?<=[A-Za-z])�", "’", text)

    return text

for col in ["title", "description", "benefits"]:
    working_df[col] = working_df[col].apply(clean_encoding)


# Check for new special characters and flag if needed 
text = working_df.loc[
    working_df["projectId"] == 90433, "description"
].iloc[0]

print(repr(text[text.find("UltraSurf")-5:text.find("UltraSurf")+12]))
print("Replacement character remains:", "�" in text)

# # Characters we've reviewed and accepted
allowed_chars = set("‘’•µ®™–₂₃“”—°…")

unexpected = []

for col in ["title", "description", "benefits"]:
    for _, row in working_df.iterrows():
        for char in set(row[col]):
            if ord(char) > 127 and char not in allowed_chars:
                unexpected.append((row["projectId"], col, char))   


if unexpected:
    print("Character validation FAILED!")

    for project_id, col, char in unexpected:
        print(f"Project {project_id}, {col}: {repr(char)}")

    raise ValueError("Unexpected characters found. Review before continuing.")
    

else:
    print("Character validation PASSED. Continuing...") 



###################################################################################
############################## CREATE DATASET ##############################
###################################################################################


working_df["model_text"] = (
    "Title: " + working_df["title"] +
    "\nDescription: " + working_df["description"] +
    "\nAnticipated Benefits: " + working_df["benefits"]
)

model_dataset = working_df[
    ["projectId", "model_text", "trlBegin", "trlCurrent", "trlEnd"]
].copy()

model_dataset["reference_trl"] = model_dataset["trlCurrent"]

model_dataset.to_pickle("techport_model_dataset.pkl")




