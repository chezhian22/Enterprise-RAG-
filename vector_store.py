from langchain.vectorstores import Chroma

def create_vector_store(docs, embeddings, persist_dir="db"):
    vectordb = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=persist_dir
    )
    vectordb.persist()
    return vectordb
