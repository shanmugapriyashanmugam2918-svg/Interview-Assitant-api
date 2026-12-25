from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama


class LLMState(TypedDict):
    question: str
    response: str
    category: str


llm = ChatOllama(model="llama3.2", temperature=0)

def answer_question(state: LLMState, focus: str) -> dict[str, str]:
    user_question = state["question"]
    prompt = f"""
    You are an interview assistant specializing in {focus}.
    Answer the question clearly and accurately.
    Question: {user_question}
    """
    llm_response = llm.invoke(prompt)
    return {"response": llm_response.content}


def frontend_node(state: LLMState) -> dict[str, str]:
    return answer_question(
        state, "frontend development, user interfaces, and client-side technologies"
    )


def backend_node(state: LLMState) -> dict[str, str]:
    return answer_question(
        state, "backend development, APIs, databases, and server-side technologies"
    )


def other_node(state: LLMState) -> dict[str, str]:
    return answer_question(state, "general technical topics")


def classifier(state: LLMState):
    question = state["question"]

    prompt = f"""
    Classify the following question into one of these categories:
    frontend, backend, or other.
    Return exactly one category name: frontend, backend, or other.
    Question: {question}
    """
    response = llm.invoke(prompt)
    category = response.content.strip().lower().rstrip(" .")
    if category not in {"frontend", "backend", "other"}:
        raise ValueError(f"Classifier returned an unsupported category: {category!r}")

    return {"category": category}


def route_category(state: LLMState) -> str:
    return state["category"]


builder = StateGraph(LLMState)
builder.add_node("frontend", frontend_node)
builder.add_node("backend", backend_node)
builder.add_node("other", other_node)
builder.add_node("classifier", classifier)
builder.add_edge(START, "classifier")
builder.add_conditional_edges(
    "classifier",
    route_category,
    {
        "frontend": "frontend",
        "backend": "backend",
        "other": "other",
    },
)
builder.add_edge("frontend", END)
builder.add_edge("backend", END)
builder.add_edge("other", END)

graph = builder.compile()
result = graph.invoke({"question": "what is React?", "response": "", "category": ""})
print(result["response"])
