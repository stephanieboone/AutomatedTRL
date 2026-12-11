import os, requests, json, time
from dotenv import load_dotenv

load_dotenv()

def get_techport_project(id):
    project_url = f"https://techport.nasa.gov/api/projects/{id}"
    headers={"Authorization" : "Bearer "+os.getenv('NASA_TECHPORT_API_KEY'),
             "User-Agent":"Safari"}

    response = requests.get(project_url, headers=headers)
    response.raise_for_status()

    project = response.json()["project"]

    for p in project["technologyOutcomes"] or []:
        if p.get("details"):
            return (p["details"])
        else:
            return "No outcomes available"

if __name__ == "__main__":
    get_techport_project(33139)