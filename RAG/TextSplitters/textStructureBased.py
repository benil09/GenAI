from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader



text = """
In LangChain, a chain is an end-to-end wrapper or pipeline that 
links together multiple modular components—such as prompt templates, large language models (LLMs), 
output parsers, memory modules, and data retrievers—into a unified, executable workflow.

Instead of making isolated API calls and manually transforming outputs between steps,
a chain establishes a predictable data flow where the output of one step seamlessly becomes the input to the next.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=0,
)

result = splitter.split_text(text) 
print(len(result))   