# from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_classic.output_parsers import ResponseSchema, StructuredOutputParser

load_dotenv()

model = ChatOpenAI(
    model="gpt-4o",
    temperature=0
)   

schema =[
    ResponseSchema(name="fact_1" , description="Fact1 about the subject "),
    ResponseSchema(name="fact_2" , description="Fact2 about the subject "),
    ResponseSchema(name="fact_3" , description="Fact3 about the subject ")
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template = "give 5 fact about the {topic}\n {format_instruction}",
    input_variables=["topic"],
    partial_variables={"format_instruction" : parser.get_format_instructions()}
)

chain = template | model | parser
result = chain.invoke({"topic":"jwt tokens"})
print(result)