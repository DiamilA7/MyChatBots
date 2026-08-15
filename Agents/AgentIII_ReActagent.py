#main goal Create a robust agent that can reason and act in a loop

from typing import TypedDict, Sequence, Annotated
from dotenv import load_dotenv  
from langchain_core.messages import BaseMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END, add_messages
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode
from IPython.display import Image


load_dotenv()


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]


@tool

def add(a: int, b: int):
    """Add two numbers together.""" 
    return a + b
def substract(a: int, b: int):
    """Subtract two numbers."""
    return a - b

def multiply(a: int, b: int):
    """Multiply two numbers."""
    return a * b
def divide(a: int, b: int):
    """Divide two numbers."""
    if b == 0:
        return "Error: Division by zero"
    return a / b

tools = [add, substract, multiply, divide  ]

model = ChatOpenAI(model="gpt-4o").bind_tools(tools)


def model_call(state: AgentState) -> AgentState:
    system_prompt = SystemMessage(
        content="You are my AI assistant, please answer my query to the best of your ability."
    )
    response = model.invoke([system_prompt] + list(state["messages"]))
    return {"messages": [response]}


def should_continue(state: AgentState):
    messages = state["messages"]
    last_message = messages[-1]
    if not last_message.tool_calls:
        return "end"
    return "continue"


tool_node = ToolNode(tools=tools)

graph = StateGraph(AgentState)
graph.add_node("agent", model_call)
graph.add_node("outils", tool_node)

graph.add_edge(START, "agent")
graph.add_conditional_edges(
    "agent",
    should_continue,
    {
        "continue": "outils",
        "end": END,
    },
)
graph.add_edge("outils", "agent")

app = graph.compile()
image_data = app.get_graph().draw_mermaid_png()
with open("REACT.png", "wb") as f:
    f.write(image_data)
print(" Graph sauvegardé en REACT.png'\n")


def print_stream(stream):
    for s in stream:
        message = s["messages"][-1]
        if isinstance(message, tuple):
            print(message)
        else:
            message.pretty_print()


inputs = {"messages": [("user", "ajoute 6 et 4 puis multiplie le résultat par 14. ensuite divise le résultat par 2,soustrait 10 de ce résultat et enfin raconte moi une bonne blague")]}
print_stream(app.stream(inputs, stream_mode="values"))