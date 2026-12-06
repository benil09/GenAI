from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel


load_dotenv()
model1 = ChatOpenAI(model = "gpt-4o-mini",temperature=0)
model2 = ChatGoogleGenerativeAI(model = "gemini-3.5-flash-lite",temperature=0)

prompt1 = PromptTemplate(
    template="Generate short and simple notes from the following text \n {text}",
    input_variables=["text"]
)
prompt2 = PromptTemplate(
    template="Generate 5 short questions from the following text \n {text}",
    input_variables=["text"]
)
prompt3 = PromptTemplate(
    template="Merge the provided notes and q/a into single document. \n notes->{notes} and q/a->{qa}",
    input_variables=["notes","qa"]
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'notes':prompt1 | model1 |parser,
    "qa":prompt2 | model2 | parser
})

merge_chain = prompt3 | model1 | parser
final_chain = parallel_chain | merge_chain

print(final_chain.invoke({"text":input("Enter your text:")}))

final_chain.get_graph().print_ascii()