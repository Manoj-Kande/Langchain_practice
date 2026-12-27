from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

# Temparature represents how much creative the model responses.
# How many tokens we need in the output response.

model = ChatOpenAI(
        model = "gpt-6-luna",
        temperature=0.1,
        max_completion_tokens=10
    )

result = model.invoke("What is the capital of India?")
print(result)
