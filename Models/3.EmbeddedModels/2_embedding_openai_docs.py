from langchain_openai import OpenAIEmbeddings

from dotenv import load_dotenv
load_dotenv()


embedding = OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=32
)

documents = [
    "Delhi is the capital of india",
    "Kolkata is the capital of the West Bengal",
    "Paris is the capital of the France"
]

result = embedding.embed_documents("Delhi is the Capital of India.")

print(str(result))