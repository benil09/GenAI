from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader = DirectoryLoader(
    path="RAG/Books",
    glob="*.pdf",
    loader_cls=PyPDFLoader)

docs = loader.load()
for document in docs:
    print(document.metadata)