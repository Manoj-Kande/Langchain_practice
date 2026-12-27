from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id =  "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text-generation"
)
model = ChatHuggingFace(llm = llm)

result = model.invoke("What is the Capital of India? and also check for the manoj kande who worked at siemens eda as a sde intern?")
print(result.content)