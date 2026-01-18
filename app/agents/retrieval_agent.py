from app.rag.retriever import hybrid_retriever

def retrieval_agent(state):
    state.documents = hybrid_retriever(state.refined_query)
    return state