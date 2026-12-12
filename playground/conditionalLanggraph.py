from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class InterviewState(TypedDict):
    answer: str
    result: str


def Success(state: InterviewState):
    return {"result": "Correct Answer"}


def Improvement(state: InterviewState):
    return {"result": "InCorrect Answer, Try again"}


def CheckAnswer(state: InterviewState):
    if state["answer"].strip().lower() == "python":
        return "correct"
    return "incorrect"


builder = StateGraph(InterviewState)
builder.add_node("success", Success)
builder.add_node("improvement", Improvement)

builder.add_conditional_edges(
    START, CheckAnswer, {"correct": "success", "incorrect": "improvement"}
)
builder.add_edge("success", END)
builder.add_edge("improvement", END)
initial_state = {"answer": "Pythoyn", "result": ""}
graph = builder.compile()
result = graph.invoke(initial_state)
print(result)
