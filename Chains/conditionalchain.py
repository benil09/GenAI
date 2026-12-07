from typing import Literal
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(description="The sentiment of the feedback")

pydantic_output_parser = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template="Classify the sentiment of the following feedback as positive or negative:\n{feedback}\n{format_instruction}",
    input_variables=["feedback"],
    partial_variables={"format_instruction": pydantic_output_parser.get_format_instructions()}
)

parser = StrOutputParser()

classifier_chain = prompt1 | model | pydantic_output_parser

print(classifier_chain.invoke({"feedback": "It was not upto the mark as expected , the product was not working as expected ."}))

prompt2 = PromptTemplate(
    template="Write a short, polite response to this positive feedback:\n{feedback}",
    input_variables=["feedback"]
)

prompt3 = PromptTemplate(
    template="Write a short, empathetic response to this negative feedback and suggest how to improve:\n{feedback}",
    input_variables=["feedback"]
)

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", prompt2 | model | parser),
    (lambda x: x.sentiment == "negative", prompt3 | model | parser),
    RunnableLambda(lambda x: "Could not classify the sentiment")
)

final_chain = classifier_chain | branch_chain
print(final_chain.invoke({"feedback": "It was not upto the mark as expected , the product was not working as expected ."}))