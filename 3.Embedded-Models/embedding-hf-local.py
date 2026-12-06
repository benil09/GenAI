from langchain_huggingface import HuggingFaceEmbeddings


huggingface_embedding_model = "meta-llama/Llama-3.1-8B-Instruct"


embedding = HuggingFaceEmbeddings(model_name=huggingface_embedding_model)
text = "Delhi is the capital of India"

# Get embedding for the text
emdedding = embedding.embed_query(text)
print(emdedding)