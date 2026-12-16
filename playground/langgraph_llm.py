from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from langchain_ollama import ChatOllama

class LLMState(TypedDict):
    question:str
    response:str

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

#first LLM Powered NODE !!

def llmNode(state:LLMState):
    user_question = state["question"]
    llm_response = llm.invoke(user_question)
    generatedAns = llm_response.content
    return{"response":generatedAns}

builder = StateGraph(LLMState)
builder.add_node("llm",llmNode)
builder.add_edge(START,"llm")
builder.add_edge("llm",END)

graph = builder.compile()
result = graph.invoke({
    "question":"what is API?",
    "response":""
})
print(result["response"])