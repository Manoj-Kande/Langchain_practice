from langchain_groq import ChatGroq
from dotenv import load_dotenv

import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature= 0,
    max_tokens = 1024,
    max_retries = 2,
    timeout = 60     
)

if __name__ == "__main__":
    response = llm.invoke("Explain What is Langchain in 3 sentences..")
    print(response.content)