from langchain.document_loaders import PyPDFLoader

def load_documents(pdf_path: str):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    return documents
