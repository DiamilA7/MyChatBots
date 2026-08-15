
#main goal: Create a form of memeory for my agent 
from typing import TypedDict, List,Union
from langchain_core.messages import HumanMessage,AIMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END 
from dotenv import load_dotenv # used to store secret stuff like API keys 

load_dotenv()

class AgentState(TypedDict):
    messages: List[Union[HumanMessage, AIMessage]]


llm = ChatOpenAI(model="gpt-4o")

def process(state:AgentState)-> AgentState:
    
    """this node will solve the request you input"""
    response=llm.invoke(state["messages"])#3
    
    state["messages"].append(AIMessage(content=response.content))#4
    print(f"\nAI: {response.content}")

    return state

graph= StateGraph(AgentState)
graph.add_node("process",process)
graph.add_edge(START,"process")
graph.add_edge("process",END)

agent = graph.compile()
   
image_data = agent.get_graph().draw_mermaid_png()
with open("Agentll.png", "wb") as f:
    f.write(image_data)
print(" Graph sauvegardé en Agentll.png'\n")
   
conversation_history=[]    
    
user_input = input("Enter ")

while user_input !="exit":
    conversation_history.append(HumanMessage(content=user_input))#1
    result=agent.invoke({"messages":conversation_history})#2
    conversation_history = result["messages"]#5
    user_input = input("Enter: ")

    with open("logging.txt","w") as file:
        
        file.write("Your conversation Log:\n")
        for messages in conversation_history:
            if isinstance(messages,HumanMessage):
                file.write(f"You: {messages.content}\n")
            elif isinstance(messages, AIMessage):  
                file.write(f"AI: {messages.content}\n")
        file.write("End of conversation")
        
print("Conversation saved to loggin.txt")          