from connectOpenAI import LLM_call


def classify_TRL(description):
    messages = [
        {
            "role" : "system",
            "content" : """Predict the current Technological Readiness Level (TRL) of the NASA project
                            Return an integer from 1 to 9."""
        },
        {
            "role": "user",
            "content": description
        }
    ]

    return LLM_call(messages).content

if __name__ == '__main__':
    print(classify_TRL("A sensor prototype was successfully validated in a lab environment."))