from typing import Dict, TypedDict 
from langgraph.graph import StateGraph #Stategraph nous permet permet juste de pouvoir créer un graph d'état, mais il ne nous permet pas de créer des noeuds. Pour cela, nous devons créer une fonction qui prend en entrée un état et qui retourne un état. Cette fonction sera notre noeud. Ensuite, nous pouvons ajouter ce noeud à notre graph d'état en utilisant la méthode add_node().
from IPython.display import Image, display

class AgentState(TypedDict):#our state schema
    message : str
    
    #ceate a simple node that adds a greeting message based on the input state

def greeting_node(state: AgentState) -> AgentState:
    
    state['message'] = "Salam" + state["message"] + " No def ?"
    
    return state 
    
# Create a state graph and add the greeting node
graph = StateGraph(AgentState)
graph.add_node("greeter", greeting_node)
graph.set_entry_point("greeter")
graph.set_finish_point("greeter")

app = graph.compile()

# Sauvegarder le graph en image PNG
image_data = app.get_graph().draw_mermaid_png()
with open("premier_graph.png", "wb") as f:
    f.write(image_data)
print(" Graph sauvegardé en 'exo1_graph.png'\n")

# Afficher le code Mermaid
print("Diagramme Mermaid du graph:")
print(app.get_graph().draw_mermaid())
print("\n" + "="*50 + "\n")

result = app.invoke({"message": " Diamil"}) # dit Exécute ce graphe avec cet état de départ."

print(result["message"])