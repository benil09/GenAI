from langchain_community.document_loaders import TextLoader
from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

model = GoogleGenerativeAI(model="gemini-3.5-flash-lite",verbose=True)

prompt = PromptTemplate(
    template= "Generate 5 mcq questions with 4 options and only the correct option on the topic {topic}.",
    input_variables=["topic"]
)

parser = StrOutputParser()

chain = prompt | model | parser



loader = TextLoader("RAG/xyz.txt", encoding='utf-8')

doc = loader.load()
res = chain.invoke({"topic": doc[0].page_content})
print(res)

print("\nAnswer the questions:")
x = input("Answers (space separated): ").split()

prompt2 = PromptTemplate(
    template=(
        "Evaluate the user's answers for the following MCQ questions.\n\n"
        "Questions:\n{questions}\n\n"
        "User's Answers:\n{answers}\n\n"
        "Give question-by-question feedback and the final score."
        "Avoid using ** everywhere . Just bold the questions, correct option and incorrect option"
    ),
    input_variables=["questions", "answers"]
)

chain2 = prompt2 | model | parser

print(chain2.invoke({"questions": res, "answers": x}))



