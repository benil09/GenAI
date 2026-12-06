from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=1.5)
result = llm.invoke("Why is the sky blue?")
print(result.text)