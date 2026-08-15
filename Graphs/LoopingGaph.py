from typing import TypedDict, Dict,List
import random
from langgraph.graph import StateGraph, END
from IPython.display import Image

class AgentState(TypedDict):
    name:str
    number:List[int]
    counter:int
    


def greeting_node(state: AgentState) -> AgentState:
    """this node greets the user"""
    state["name"] = f"OSS,{state['name']} langgraph ha dou ? omoroi ka"
    state["counter"]=0
    return state    

def random_node(state: AgentState) -> AgentState:
    """this node generates a random number from 0 to 10"""
    state["number"].append(random.randint(0, 10))
    state["counter"]+=1
    
    return state

def should_continue(state: AgentState) -> bool:
    """this node decides if the graph should continue or not"""
    if state["counter"] < 5:
        print("Entering loop,")
        return "loop" #continue looping until counter reaches 5
    else:
        return"exit" #exit the loop when counter reaches 5
    
    
    
graph = StateGraph(AgentState)
graph.add_node("greeting", greeting_node)
graph.add_node("random", random_node)
graph.add_edge("greeting", "random")

graph.add_conditional_edges(#apres  random on passe par le noeud should_continue pour savoir si on continue ou pas
    "random", #Source node
    should_continue, #Action
    {
        "loop": "random",
        "exit": END
    }
)

graph.set_entry_point("greeting")
app = graph.compile()

"""AFFICHAGE DU GRAPHE"""
image_data = app.get_graph().draw_mermaid_png()
with open("LoopingGraph.png", "wb") as f:
    f.write(image_data)
print(" Graph sauvegardé en LoopingGraph.png'\n")

result = app.invoke({"name": "Diamil", "number": [], "counter": 0})
print(result["name"])
print(result["number"])