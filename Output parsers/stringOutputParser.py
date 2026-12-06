from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation",
    # huggingfacehub_api_token=os.getenv("HF_API_KEY"),
)

model = ChatHuggingFace(llm = llm)
# model = ChatOpenAI(
#     model_name="gpt-4o-mini",
#     temperature=0,
# )

# 1st prompt ->  detailed
template1 = PromptTemplate(
    template = "Write a detailed description on the {topic}",
    input_variables = ['topic'],
    
)
# 2nd Prompt -> summary
template2 = PromptTemplate(
    template = "Summarise the following text in 5 lines : {text}",
    input_variables = ['text'],
)

prompt1_response = template1.invoke({"topic":"Distributed Transaction"})
result = model.invoke(prompt1_response)
prompt2_response = template2.invoke({"text":result.content})
resp = model.invoke(prompt2_response)

# parser = StrOutputParser()

# chain = template1 | model | parser | template2 | model | parser

# print(chain.invoke({"topic":"Distributed Transaction"}))

print(resp.content)