from typing import TypedDict 
from langgraph.graph import StateGraph, START, END
from IPython.display import Image

class AgentState(TypedDict):
    
    number1: int
    operation1: str
    number2: int
    number3: int
    operation2: str
    number4: int
    finalNumber1: int
    finalNumber2: int
    

def adder(state: AgentState) -> AgentState:
    """ths node adds the 2 numbers"""
    state["finalNumber"] = state["number1"] + state["number2"]
    return state

def subtractor(state: AgentState) -> AgentState:
    """this node subtracts the 2 numbers"""
    state["finalNumber1"] = state["number1"] - state["number2"]
    return state

def decide_next_node(state:AgentState)->AgentState:
    """this node will select the next node to the graph"""
    if state["operation1"] == "+":
        return "addition_operation"
    elif state["operation1"] == "-":
        return "subtraction_operation"
    

    
    
def adder_2(state: AgentState) -> AgentState:
    """this node adds the 2 numbers"""
    state["finalNumber2"] = state["number3"] + state["number4"]
    return state

def subtractor_2(state: AgentState) -> AgentState:
    """this node subtracts the 2 numbers"""
    state["finalNumber2"] = state["number3"] - state["number4"]
    return state

def decide_next_node_2(state:AgentState)->AgentState:
    """this node will select the next node to the graph"""
    if state["operation2"] == "+":
        return "addition_operation_2"
    elif state["operation2"] == "-":
        return "subtraction_operation_2"

    
Mygraph = StateGraph(AgentState)
Mygraph.add_node("add_node", adder)
Mygraph.add_node("subtract_node", subtractor)
Mygraph.add_node("router", lambda state: state)#passage through node
Mygraph.add_node("add_node_2", adder_2)
Mygraph.add_node("subtract_node_2", subtractor_2)
Mygraph.add_node("router_2", lambda state: state)#passage through node

"""Liaisons"""
Mygraph.add_edge(START, "router")
Mygraph.add_conditional_edges(
    "router",
    decide_next_node,
   {
       "addition_operation": "add_node",
       "subtraction_operation": "subtract_node"
   })

Mygraph.add_conditional_edges("router_2", decide_next_node_2, {
    "addition_operation_2": "add_node_2",
    "subtraction_operation_2": "subtract_node_2"
})

Mygraph.add_edge("add_node", "router_2")
Mygraph.add_edge("subtract_node", "router_2")
Mygraph.add_edge("add_node_2", END)
Mygraph.add_edge("subtract_node_2", END)

app =Mygraph.compile()

"""AFFICHAGE DU GRAPHE"""
image_data = app.get_graph().draw_mermaid_png()
with open("EXO4_2cond.png", "wb") as f:
    f.write(image_data)
print(" Graph sauvegardé en 'EXO4_2cond.png'\n")

"""invoke the graph with a state"""
result = app.invoke({"number1": 10, "operation1": "-", "number2": 5, "number3": 20, "operation2": "+", "number4": 5, "finalNumber1": 0, "finalNumber2": 0})
print(result["finalNumber1"], result["finalNumber2"])

""" Autre maniere de faire invoke du graph
initial_state1 = AgentState({"number1": 10, "operation1": "+", "number2": 5, "number3": 20, "operation2": "-", "number4": 5, "finalNumber1": 0, "finalNumber2": 0})
print(app.invoke(initial_state1))"""