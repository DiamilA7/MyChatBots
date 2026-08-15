# goal how to implement LLM in our graphs
from IPython.display import Image, display
from typing import TypedDict, List
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END 
from dotenv import load_dotenv # used to store secret stuff like API keys 

load_dotenv()

class AgentState(TypedDict):
    messages: List[HumanMessage]
llm = ChatOpenAI(model="gpt-4o")

def process(state: AgentState) -> AgentState:

    response = llm.invoke(state["messages"])
    print(f"\nAI: {response.content}")
    return state

graph= StateGraph(AgentState)
graph.add_node("process",process)
graph.add_edge(START,"process")
graph.add_edge("process",END)
agent = graph.compile()

# affichage  du graph
image_data = agent.get_graph().draw_mermaid_png()
with open("Agent1.png", "wb") as f:
    f.write(image_data)
print(" Graph sauvegardé en Agent1.png'\n")

user_input = input("enter ")
agent.invoke({"messages" : [HumanMessage(content=user_input)]})
