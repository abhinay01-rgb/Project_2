from langchain_openai import ChatOpenAI
from app.config import MODEL_FAST

llm = ChatOpenAI(model=MODEL_FAST, temperature=0)

def faithfulness_agent(state):
    prompt = f'''
    Evaluate whether the answer is fully grounded in the provided evidence.
    Return a score between 0 and 1.

    Answer:
    {state.answer}

    Evidence:
    {state.documents}
    '''

    response = llm.invoke(prompt)
    try:
        score = float(response.content.strip())
    except:
        score = 0.0

    state.faithfulness_score = score
    state.is_valid = score >= 0.95
    return state