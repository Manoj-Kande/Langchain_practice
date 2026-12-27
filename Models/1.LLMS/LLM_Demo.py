from langchain_openai import OpenAI

from dotenv import load_dotenv

import os

load_dotenv()

llm = OpenAI(
    model = "gpt-3.5-turbo-instruct",
    api_key=os.getenv("OPENAI_API_KEY_V2")
)

result = llm.invoke("What is the Capital of India")

print(result)