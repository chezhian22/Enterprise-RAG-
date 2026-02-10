from document_loader import load_documents
from text_splitter import split_documents
from embeddings import load_embeddings
from vector_store import create_vector_store
from retriever import get_retriever
from llm import load_llm
from rag_chain import build_rag_chain

PDF_PATH = "document.pdf"

def main():
    documents = load_documents(PDF_PATH)
    docs = split_documents(documents)

    embeddings = load_embeddings()
    vector_db = create_vector_store(docs, embeddings)

    retriever = get_retriever(vector_db)
    llm = load_llm()

    rag_chain = build_rag_chain(llm, retriever)

    while True:
        query = input("\nAsk a question (type 'exit' to quit): ")
        if query.lower() == "exit":
            break

        result = rag_chain(query)

        print("\nAnswer:\n", result["result"])
        print("\nSources:")
        for doc in result["source_documents"]:
            print("-", doc.metadata.get("source"))

if __name__ == "__main__":
    main()
