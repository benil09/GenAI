from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()


llm = ChatOpenAI(model="gpt-4o-mini",temperature=0);


prompt = PromptTemplate(
    template = "Generate 5 interesting facts about {topic}",
    input_variables=["topic"]
)

parser = StrOutputParser()

chain = prompt | llm | parser

res=chain.invoke({"topic":"apache kafka"})
# print(res)
chain.get_graph().print_ascii()
