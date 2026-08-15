from typing import TypedDict, Dict,List
import random
from langgraph.graph import StateGraph, END
from IPython.display import Image

class AgentState(TypedDict):
    secretNumber:int
    counter:int
    lower_bound:int
    higher_bound:int
    guessedNumber:int
    
       

def random_node(state: AgentState) -> AgentState:
    """this node generates a random number from 0 to 10"""
    state["secretNumber"]= random.randint(state["lower_bound"], state["higher_bound"])
    return state

def guessing_node(state: AgentState) -> AgentState:
    """this node checks if the guess is correct"""
    state["guessedNumber"] = random.randint(state["lower_bound"], state["higher_bound"])
    state["counter"] += 1
    return state

def hint_node(state: AgentState) -> AgentState:
    """this node gives a hint if the guess is too high or too low"""
    if state["secretNumber"] < state["guessedNumber"]:
        print(f"state['secretNumber'] = {state['secretNumber']}, state['guessedNumber'] = {state['guessedNumber']}, lower")
        state["higher_bound"] = state["guessedNumber"]- 1
        
    elif state["secretNumber"] > state["guessedNumber"]:
        print(f"state['secretNumber'] = {state['secretNumber']}, state['guessedNumber'] = {state['guessedNumber']}, higher")
        state["lower_bound"] = state["guessedNumber"]+ 1
    else:
        print("Congratulations! You've guessed the number!")
    return state

def should_continue(state: AgentState) -> bool:
    """this node decides if the graph should continue or not"""
    if state["counter"] < 7 and state["secretNumber"] != state["guessedNumber"]:
        print("Entering loop,")
        return "loop" #continue looping until counter reaches 5
    else:
        return"exit" #exit the loop when counter reaches 5
    
    
    
graph = StateGraph(AgentState)
graph.add_node("random", random_node)
graph.add_node("guessing", guessing_node)
graph.add_node("hint", hint_node)   
graph.add_edge("random", "guessing")
graph.add_edge("guessing", "hint")
graph.add_conditional_edges(#apres  random on passe par le noeud should_continue pour savoir si on continue ou pas
    "hint", #Source node
    should_continue, #Action
    {
        "loop": "guessing", #if the action returns "loop" we go to the guessing node
        "exit": END
    }
)

graph.set_entry_point("random")
app = graph.compile()

"""AFFICHAGE DU GRAPHE"""
image_data = app.get_graph().draw_mermaid_png()
with open("EXO5LoopingGraph.png", "wb") as f:
    f.write(image_data)
print(" Graph sauvegardé en LoopingGraph.png'\n")

result = app.invoke({"secretNumber": 0, "counter": 0, "lower_bound": 1, "higher_bound": 10, "guessedNumber": 0})
print(result["guessedNumber"])