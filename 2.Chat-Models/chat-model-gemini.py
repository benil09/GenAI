from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro",temperature=1.5)
result = llm.invoke("Warm analog Rhodes chords, soft tape hiss, gentle upright bass groove, calm nocturnal atmosphere")
print(result.text)


