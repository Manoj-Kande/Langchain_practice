from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
import os 

load_dotenv()


model = ChatGroq(model="openai/gpt-oss-20b",api_key=os.getenv("GROQ_API_KEY"))

# model = ChatOpenAI(
#     model= "openai/gpt-oss-20b",
#     base_url = os.getenv("GROQ_BASE_URL"),
#     api_key= os.getenv("GROQ_API_KEY") 
# )


result = model.invoke("what is the capital of the India?")
print(result.content)