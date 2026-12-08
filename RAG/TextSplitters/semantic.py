from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
from langchain_experimental.text_splitter import SemanticChunker

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

text_splitter = SemanticChunker(
    embedding,
    breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=1,
    buffer_size=2  # look 2 sentences ahead
)

sample = """
In LangChain, a chain is an end-to-end wrapper or pipeline that links together multiple modular 
components—such as prompt templates, large language models (LLMs), output parsers, memory modules, 
and data retrievers—into a unified, executable workflow. The work includes building tools, infrastructure,
and test frameworks used in RTL-simulations, c-simulations, Emulation, FPGA, and on Silicon.

NVIDIA pioneered accelerated computing. 
Today, our AI infrastructure powers global intelligence, transforming every industry.
"""

docs = text_splitter.create_documents([sample])
print(len(docs))
print(docs)
