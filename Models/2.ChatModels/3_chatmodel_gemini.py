from langchain_google_genai import ChatGoogleGenerativeAI
import os

from dotenv import load_dotenv
load_dotenv()


model = ChatGoogleGenerativeAI(
    model = "gemini-flash-lite-latest",
    api_key = os.getenv("GOOGLE_API_KEY"),
    timeout = 30,
    max_retries = 1
)

result = model.invoke("what is the capital of India?")

# print(result.content)
print(result.text)