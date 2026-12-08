from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_chroma import Chroma

load_dotenv()

documents = [
    Document(
        page_content="Python is a high-level, interpreted programming language known for its readability.",
        metadata={"source": "python_guide.txt", "topic": "programming", "page": 1},
    ),
    Document(
        page_content="LangChain is a framework for developing applications powered by large language models.",
        metadata={"source": "langchain_docs.txt", "topic": "ai", "page": 1},
    ),
    Document(
        page_content="Vector databases store embeddings to enable fast semantic similarity search.",
        metadata={"source": "vector_db_intro.pdf", "topic": "databases", "page": 3},
    ),
    Document(
        page_content="Retrieval-Augmented Generation (RAG) combines external knowledge retrieval with LLM generation.",
        metadata={"source": "rag_overview.pdf", "topic": "ai", "page": 2},
    ),
    Document(
        page_content="Text splitters break large documents into smaller chunks to fit within model context windows.",
        metadata={"source": "langchain_docs.txt", "topic": "nlp", "page": 5},
    ),
]

vector_store = Chroma(
    embedding_function=OpenAIEmbeddings(),
    collection_name="Chroma_db",
    persist_directory="Chroma",
)

vector_store.add_documents(documents)
res = vector_store.get(
    include=["ids", "metadatas", "distances"]  
)

res_1 = vector_store.similarity_search(
    query="What is RAG?",
    k=1
)
res_2 = vector_store.similarity_search_with_score(
    query="What is RAG?",
    k=1
)

# print(res_1)
# print(res_2)

print(res)