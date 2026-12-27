from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2",
    task="feature-extraction"
)

documents = [
    "Delhi is the capital of india",
    "Kolkata is the capital of the West Bengal",
    "Paris is the capital of the France"
]

vector = embedding.embed_documents(documents)
print(vector)