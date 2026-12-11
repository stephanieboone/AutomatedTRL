from connectOpenAI import LLM_call
from tools import tools,get_trl_definitions, get_outcome_details
import json

def verify_TRL(project_id, description, classifier_TRL):
    messages = [
        {
            "role" : "system",
            "content" : """You are a NASA TRL Verification agent.
                            
                            Judge the intial TRL classification made by the classifier.
                            
                            Keep this in mind about the NASA project descriptions/data:
                            - The description can have incomplete information 
                            or not enough information to make an informed decision.
                            - Missing evidence does not mean that milestones haven't been completed.
                            - However, don't assume all planned items have been completed.
                            
                            - Evaluate supplementary details if evidence is not sufficient.
                            
                            Based on this information, give a revised current TRL score.
                            
                            Return an integer between 1 and 9 only. No markdowns or symbols.
                            eg. 2
                        """
        },
        {
            "role": "user",
            "content": f'''
            project id : {project_id}
            project description : {description}
            Initial classifier TRL prediction : {classifier_TRL}
            '''
        }
    ]

    for i in range(3):
        response = LLM_call(messages,tools)
        print(response.model_dump())

        if response.tool_calls:
            messages.append(response)

            for tool_call in response.tool_calls:
                function_called = tool_call.function.name
                arguments = json.loads(tool_call.function.arguments)

                if function_called == "get_trl_definitions":
                    selected_trl_defs = get_trl_definitions(**arguments)

                    print(arguments)
                    print(function_called)

                    messages.append({
                        "role":"tool",
                        "tool_call_id" : tool_call.id,
                        "content" : json.dumps(selected_trl_defs)
                    })
                elif function_called == "get_outcome_details":
                    additional_details = get_outcome_details(**arguments)
                    print(arguments)
                    print(function_called)

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": json.dumps(additional_details)
                    })

        if not response.tool_calls:
            return response.content

    return LLM_call(messages).content


