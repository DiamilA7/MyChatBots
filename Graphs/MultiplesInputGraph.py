from typing import TypedDict, List
from langgraph.graph  import StateGraph
from IPython.display import Image, display
import math

class AgentState(TypedDict):
    values: List[int]
    name: str
    operation: str
    result: str
     
     
def process_values( state: AgentState) -> AgentState:
   print(state)
   if state["operation"] == "+":
      state["result"] = f"Hello {state['name']}! The sum of your values is {sum(state['values'])}." 
      
   elif state["operation"] == "*":
       state["result"] = f"Hello {state['name']}! The product of your values is {math.prod(state['values'])}." 
   else:
       state["result"] = "Unknown operation."
    
   return state

graph = StateGraph(AgentState)

graph.add_node("processor", process_values)
graph.set_entry_point("processor")
graph.set_finish_point("processor")

app = graph.compile()

""""image_data = app.get_graph().draw_mermaid_png()
with open("graphII.png", "wb") as f:
    f.write(image_data)
print(" Graph sauvegardé en 'graphII.png'\n")

# Afficher le code Mermaid
print("Diagramme Mermaid du graph II:")
print(app.get_graph().draw_mermaid())
print("\n" + "="*50 + "\n")"""

resultat= app.invoke({"name": "Diamil", "values": [1, 2, 5], "operation": "+"})

print(resultat["result"])