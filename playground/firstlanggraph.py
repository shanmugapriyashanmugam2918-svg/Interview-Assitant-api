from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class GraphState(TypedDict):
    name:str
    message:str

def greeting_node(state:GraphState):
    print("State recived by node: ", state)
    userName=state["name"]
    return{
        "message":f"Hello {userName} !!"
    }
def greeting_node2(state:GraphState):
    print("State recived by node: ", state)
    currentMsg=state["message"]
    update=currentMsg+ "Let start the Learning and win !!"
    return{
        "message":update
    }
builder = StateGraph(GraphState)
builder.add_node("greeting",greeting_node)
builder.add_node("greeting2",greeting_node2)
builder.add_edge(START,"greeting")
builder.add_edge("greeting","greeting2")
builder.add_edge("greeting2",END)
graph = builder.compile()
result = graph.invoke({
    "name":"priya",
    "message":""
})

print(result)