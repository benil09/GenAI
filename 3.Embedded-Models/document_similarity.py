from langchain_openai import OpenAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv
import numpy as np

#Load environment variables from .env file
load_dotenv()

# Load OpenAI embeddings

embeddings = OpenAIEmbeddings(model="text-embedding-3-large",dimensions=300)

document= [
   "Python is a popular programming language used for web development and automation.",
   "Machine learning allows computers to learn from data and make predictions.",
   "LangChain is a framework used to build applications powered by large language models.",
   "MongoDB is a NoSQL database that stores data in flexible JSON-like documents.",
   "React is a JavaScript library used to build interactive user interfaces."
]

query = "Tell me about Virat Kohli"

doc_embedding = embeddings.embed_documents(document)
# print(doc_embedding)
query_embedding = embeddings.embed_query(query)
# print(query_embedding)


scores = cosine_similarity([query_embedding], doc_embedding)[0]
print("Similarity scores are :",scores)
index,score=sorted(enumerate(scores),key=lambda x: x[1])[-1]

print(document[index])
print("Score is :",score)

