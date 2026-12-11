from trl_prompts import trl_description
from get_project_details import get_techport_project

def get_outcome_details(project_id):
    return get_techport_project(project_id)

def get_trl_definitions(start_range_trl, end_range_trl):

    if not 1 <= start_range_trl <= end_range_trl <= 9:
        raise ValueError("TRL range is not between 1 and 9")

    definitions_dict = {level: trl_description[level] for level in range(start_range_trl, end_range_trl+1)}
    return definitions_dict

tools = [{ "type":"function",
          "function":
              {
                  "name": "get_trl_definitions",
                  "description" : "Retrieve the NASA TRL definitions for a specific range of TRL Levels to help with classification",
                  "parameters" : {
                      "type" : "object",
                      "properties" : {
                          "start_range_trl" :{
                          "type":"integer",
                              "minimum":1,
                              "maximum" : 9,
                              "description":"Lower bound of the TRL Level relevant for the classification of this project"
                      },
                          "end_range_trl" : {
                             "type":"integer",
                              "minimum":1,
                              "maximum" : 9,
                              "description":"Upper bound of the TRL Level relevant for the classification of this project, must be greater than or equal to start_range_trl."
                          }
                      },
                      "required":["start_range_trl","end_range_trl"],
                  }
          }
          },
{ "type":"function",
          "function":
              {
                  "name": "get_outcome_details",
                  "description" : """Retrieve additional details of the project's outcome 
                  or other supplemental documents to help with classification
                  when the description is not sufficient to make a decision""",
                  "parameters" : {
                      "type" : "object",
                      "properties" : {
                          "project_id" : {
                              "type" : "integer",
                              "description" : "Unique NASA TechPort ID of the project being classified"
                          }
                      },
                          "required" :["project_id"],
          }
          }
  }
         ]

if __name__ == "__main__":
    print(get_trl_definitions(3,7))