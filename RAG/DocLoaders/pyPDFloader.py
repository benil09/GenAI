from langchain_community.document_loaders import TextLoader , PyPDFLoader
from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = GoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=0,verbose=True)

loader = PyPDFLoader("RAG/abcd.pdf")
docs = loader.load()

print(docs[0].page_content)
print("\n")
print("\n")
print("\n")
print("\n")
print(docs[0].metadata)
