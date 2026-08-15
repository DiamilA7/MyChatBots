from typing import TypedDict 
from langgraph.graph import StateGraph, START, END
from IPython.display import Image

class AgentState(TypedDict):
    
    number1: int
    operation: str
    number2: int
    finalNumber: int
    

def adder(state: AgentState) -> AgentState:
    """ths node adds the 2 numbers"""
    state["finalNumber"] = state["number1"] + state["number2"]
    return state

def subtractor(state: AgentState) -> AgentState:
    """this node subtracts the 2 numbers"""
    state["finalNumber"] = state["number1"] - state["number2"]
    return state

def multiplier(state: AgentState) -> AgentState:
    """this node multiplies the 2 numbers"""
    state["finalNumber"] = state["number1"] * state["number2"]
    return state

def divider(state: AgentState) -> AgentState:
    """this node divides the 2 numbers"""
    state["finalNumber"] = state["number1"] / state["number2"]
    return state

def decide_next_node(state:AgentState)->AgentState:
    """this node will select the next node to the graph"""
    if state["operation"] == "+":
        return "addition_operation"
    elif state["operation"] == "-":
        return "subtraction_operation"
    elif state["operation"] == "*":
        return "multiplication_operation"
    elif state["operation"] == "/":
        return "division_operation"

    
Mygraph = StateGraph(AgentState)
Mygraph.add_node("add_node", adder)
Mygraph.add_node("subtract_node", subtractor)
Mygraph.add_node("multiplier_node", multiplier)
Mygraph.add_node("divider_node", divider)
Mygraph.add_node("router", lambda state: state)#passage through node

"""Liaisons"""
Mygraph.add_edge(START, "router")
Mygraph.add_conditional_edges(
    "router",
    decide_next_node,
   {
       "addition_operation": "add_node",
       "subtraction_operation": "subtract_node",
       "multiplication_operation": "multiplier_node",
       "division_operation": "divider_node"
   })
Mygraph.add_edge("add_node", END)
Mygraph.add_edge("subtract_node", END)
Mygraph.add_edge("multiplier_node", END)
Mygraph.add_edge("divider_node", END)

app =Mygraph.compile()

"""AFFICHAGE DU GRAPHE"""
image_data = app.get_graph().draw_mermaid_png()
with open("ConditionalGraph.png", "wb") as f:
    f.write(image_data)
#print(" Graph sauvegardé en 'ConditionalGraph.png'\n")

"""invoke the graph with a state
result = app.invoke({"number1": 10, "operation": "-", "number2": 5, "finalNumber": 0})
print(result["finalNumber"])"""

""" Autre maniere de faire invoke du graph"""
initial_state1 = AgentState({"number1": 10, "operation": "/", "number2": 5})
print(app.invoke(initial_state1))