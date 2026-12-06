
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_classic.output_parsers import ResponseSchema, StructuredOutputParser
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()


model = ChatOpenAI(
    model = "gpt-4o-mini",
    temperature=0
)

class Person(BaseModel):

    name: str = Field(description="Name of the person")
    age:int = Field(gt=18,lt=29 , description="age of the person")
    city:list[str] = Field(description="City which the person visited")

person_parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Tell me the name, age and city visited by person who is a {subject}\n{format_instructions}",
    input_variables=["subject"],
    partial_variables={"format_instructions":person_parser.get_format_instructions()}
)

chain = template | model | person_parser
prompt = template.invoke({"subject":"good actor"})
result = chain.invoke(prompt)
print(result)
 

