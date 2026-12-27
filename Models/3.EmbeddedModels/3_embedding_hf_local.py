from langchain_huggingface import HuggingFaceEmbeddings

embedding  = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)

# text = "Delhi is the capital of india"
documents = [
    "Delhi is the capital of india",
    "Kolkata is the capital of the West Bengal",
    "Paris is the capital of the France"
]

vector = embedding.embed_documents(documents)
print(str(vector))