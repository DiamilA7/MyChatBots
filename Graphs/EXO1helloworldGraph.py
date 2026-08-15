from typing import TypedDict
from langgraph.graph import StateGraph
from IPython.display import Image, display


class EtatAgent(TypedDict):
    
   person: str
   message: str
   
def NoeudCompliment(etat: EtatAgent) -> EtatAgent:
    
    etat["message"] = etat["person"]+etat["message"] 
    return etat

def NoeudEncouragement(etat: EtatAgent) -> EtatAgent:
    
    etat["message"] =  etat["message"] + "Soit consistante et tu verras que tu sera la reine des IA insha allah!"
    return etat

myAgent = StateGraph(EtatAgent)
myAgent.add_node("complimenteur", NoeudCompliment)
myAgent.add_node("encourageur", NoeudEncouragement)


myAgent.set_entry_point("complimenteur")
myAgent.add_edge("complimenteur", "encourageur")# ajout de edge pour que le graph puisse passer du noeud compliment au noeud encouragement
myAgent.set_finish_point("encourageur")

app = myAgent.compile()

image_data = app.get_graph().draw_mermaid_png()
with open("premier graph.png", "wb") as f:
    f.write(image_data)
print(" Graph sauvegardé en 'graph.png'\n")
result = app.invoke({"person": "Diamil", "message": " C'est amazing que tu te mets à apprendre Langgraph. "})

print(result["message"])

