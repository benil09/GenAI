from langchain_community.document_loaders import WebBaseLoader
from langchain_community.document_loaders import TextLoader , PyPDFLoader
from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = GoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=0,verbose=True)

parser = StrOutputParser()

prompt = PromptTemplate(
    template = "Answer the following  question \n {question} based on the following text \n {text}",
    input_variables=["question","text"],
)

loader = WebBaseLoader("https://www.flipkart.com/apple-macbook-neo-a18-pro-2026-pro-8-gb-256-gb-ssd-tahoe-mhff4hn-a/p/itm8c46a289d349a?pid=COMHZQX42XFPXDAE&lid=LSTCOMHZQX42XFPXDAENG1ZCN&marketplace=FLIPKART&store=6bo%2Fb5g&srno=b_1_1&otracker=browse&fm=organic&iid=ee1f28e5-6e82-41dc-a74c-0cad927c97cf.COMHZQX42XFPXDAE.SEARCH&ppt=None&ppn=None&ssid=hyu42wqjfk0000001796622356972&ov_redirect=true")
docs = loader.load()

chain = prompt | model | parser
print(chain.invoke({"question":"what is the price of the product","text":docs[0].page_content}))



