from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()


embedding = OpenAIEmbeddings(model="text-embedding-3-large",dimensions=32)
docs = [
    "Delhi is the capital of India",
    "Patna is the capital of Bihar",
    "What is AI?",
    "France is located in Paris"
]
embeddings = embedding.embed_documents(docs)
print(embeddings)

# print(f"Length of embeddings: {len(embeddings)}")
# print(f"Length of each embedding: {len(embeddings[0])}")
# print(f"Shape of embeddings: {np.array(embeddings).shape}")
