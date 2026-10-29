# Pull TechPort Project Data via the TechPort API

import requests
from getpass import getpass
import json
import random

# starting with 30 projects initially, can expand this for the real dataset
num_projects = 30

random.seed(42)


url = "https://techport.nasa.gov/api/projects"

params = {"updatedSince": "2026-01-01"}  #only projects updated since this data

token = getpass("Enter your NASA API token: ")  ## get API token from https://techport.nasa.gov/help/api#/default/get_api_projects

headers = {
    "Accept": "application/json",
    "Authorization": f"Bearer {token}",
    "User-Agent": "Mozilla/5.0"
}

# send API request
response = requests.get(url, params=params, headers=headers)
data = response.json()
with open("techport_projects.json", "w") as file:
    json.dump(data, file, indent=4)


# Randomize project IDs
project_ids = [project["projectId"] for project in data["projects"]]

random.shuffle(project_ids)


# Take those project IDs and pull their full project info
# Retrieve detailed project records
json_data = []

for project_id in project_ids:
    project_url = f"https://techport.nasa.gov/api/projects/{project_id}"
    response = requests.get(project_url, headers=headers)

    if response.status_code == 200:
        project_data = response.json()
        
        # want to make sure there is a valid TRL value for Current TRL
        # and that the text fields are not blank/NaN
        project = project_data["project"]
        if (
            project.get("trlCurrent") in range(1, 10)
            and all(project.get(col) for col in ["title", "description", "benefits"])
        ):
            json_data.append(project_data)

    if len(json_data) == num_projects:
        break

# validation check
print(f"Eligible projects collected: {len(json_data)}")

if len(json_data) < num_projects:
    raise ValueError(
        f"Only found {len(json_data)} eligible projects. "
        f"Requested {num_projects}."
    )

# convert json to dataframe
import pandas as pd

df = pd.json_normalize([item["project"] for item in json_data])

# check that our projects based the filtering checks
if not df["trlCurrent"].between(1, 9).all():
    raise ValueError("Invalid or missing current TRL found.")

print("TRL eligibility validation PASSED.")

# save to pickle to keep nested info
df.to_pickle("techport_df.pkl")