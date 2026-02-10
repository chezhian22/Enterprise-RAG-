def get_retriever(vector_db, search_type="mmr", k=4):
    return vector_db.as_retriever(
        search_type=search_type,
        search_kwargs={
            "k": k,
            "fetch_k": 10
        }
    )
