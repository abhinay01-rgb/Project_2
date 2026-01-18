from app.agents.orchestrator import build_graph
from app.state import AgentState

if __name__ == "__main__":
    graph = build_graph()

    state = AgentState(
        user_query="What are evidence-based approaches for managing hypertension?"
    )

    result = graph.invoke(state)

    print("\nAnswer:\n", result.answer)
    print("\nCitations:", result.citations)
    print("\nFaithfulness Score:", result.faithfulness_score)
    print("\nValid Output:", result.is_valid)