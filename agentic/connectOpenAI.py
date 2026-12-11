import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

def LLM_call(prompt,tools=None):
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_API_BASE_URL = os.getenv("OPENAI_API_BASE_URL")
    OPENAI_API_MODEL = os.getenv("OPENAI_API_MODEL")
    vt_arc_gpt_model = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_API_BASE_URL)

    test_response = vt_arc_gpt_model.chat.completions.create(
        model=OPENAI_API_MODEL,
        messages= prompt,
        tools=tools
    )

    return test_response.choices[0].message

if __name__ == "__main__":
    prompt = [{"role": "user", "content": "What is NASA TRL?"}]
    print(LLM_call(prompt))

