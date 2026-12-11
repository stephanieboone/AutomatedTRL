import json, csv
import re

from classifier import classify_TRL
from verifier import verify_TRL

def parse_trl(response):
    match_trl = re.findall(r"\b[1-9]\b", response)

    if len(match_trl) != 1:
        raise ValueError(f"Invalid TRL value : {response}")

    return int(match_trl[0])


with open("../data/splits/test.jsonl","r") as f:
    projects = [json.loads(line) for line in f]

with open("results/agentic_results_new.csv", "w", newline="") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["project_id","actual","classifier_trl","verifier_trl"])

    for project in projects:
        project_id = int(project["project_id"])
        description = project["text_masked"]
        actual = int(project["label"])

        classifier_TRL = parse_trl(classify_TRL(description).strip())
        verifier_TRL = parse_trl(verify_TRL(project_id, description, classifier_TRL).strip())

        writer.writerow([project_id, actual, classifier_TRL, verifier_TRL])

        csv_file.flush()

        print(project_id, actual, classifier_TRL, verifier_TRL)

