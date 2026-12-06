from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
# from langchain.chains import SimpleSequentialChain
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini",temperature=0)

prompt1 = PromptTemplate(
    template="Give me the descritpion of the movie {movie} which includes the actor names and the director name with their roles",
    input_variables=["movie"]
)

prompt2 = PromptTemplate(
    template = "Based on the description {description}, suggest a movie that is similar to it.",
    input_variables=["description"]
)

output_parser = StrOutputParser()
chain = prompt1 | model | output_parser | prompt2 | model | output_parser

res = chain.invoke({"movie": "Ramayan 2026"})
print(res)


