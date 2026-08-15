from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image


# ============================================================================
# Définition du State
# ============================================================================
# Le State est la mémoire partagée entre tous les nœuds.
# C'est simplement un dictionnaire dont on décrit la structure avec TypedDict.
#
# Ce nom (AgentState) est libre : on pourrait l'appeler CalculState,
# MonEtat ou Banane. L'important est d'utiliser le même nom partout.
# ============================================================================

class AgentState(TypedDict):
    number1: int
    operation: str
    number2: int
    finalNumber: int


# ============================================================================
# NŒUD 1 : Addition
# ============================================================================
# Un nœud reçoit TOUJOURS un State et retourne TOUJOURS un State.
#
# Son rôle est de modifier les données, PAS de choisir le prochain nœud.
# ============================================================================

def adder(state: AgentState) -> AgentState:
    state["finalNumber"] = state["number1"] + state["number2"]
    return state


# ============================================================================
# NŒUD 2 : Soustraction
# ============================================================================

def subtractor(state: AgentState) -> AgentState:
    state["finalNumber"] = state["number1"] - state["number2"]
    return state


# ============================================================================
# FONCTION DE ROUTAGE
# ============================================================================
# ATTENTION :
# Ce n'est PAS un nœud.
#
# Cette fonction ne modifie normalement pas le State.
# Son unique responsabilité est de répondre à la question :
#
#     "Vers quel nœud dois-je aller ?"
#
# Elle retourne donc une chaîne de caractères et NON un AgentState.
# ============================================================================

def decide_next_node(state: AgentState):

    if state["operation"] == "+":
        return "addition_operation"

    elif state["operation"] == "-":
        return "subtraction_operation"


# ============================================================================
# Création du graphe
# ============================================================================

Mygraph = StateGraph(AgentState)


# ============================================================================
# Déclaration des nœuds
# ============================================================================
# add_node() indique simplement que ces nœuds existent.
# Cela ne crée encore aucun chemin entre eux.
# ============================================================================

Mygraph.add_node("add_node", adder)
Mygraph.add_node("subtract_node", subtractor)


# ============================================================================
# NŒUD ROUTER
# ============================================================================
# Ce nœud ne fait volontairement rien.
#
# lambda state: state est équivalent à :
#
# def router(state):
#     return state
#
# Il sert uniquement de point de décision.
# Une fois ce nœud exécuté, LangGraph appellera decide_next_node().
#
# Dans des graphes plus complexes, ce router pourrait préparer les données
# avant de choisir le prochain chemin.
# ============================================================================

Mygraph.add_node("router", lambda state: state)


# ============================================================================
# LIAISONS DU GRAPHE
# ============================================================================

# START est un point de départ spécial.
# Il n'exécute aucune fonction.
# Il indique simplement où commence le graphe.

Mygraph.add_edge(START, "router")


# ============================================================================
# ROUTAGE CONDITIONNEL
# ============================================================================
# Après avoir exécuté le nœud "router",
# LangGraph appelle decide_next_node(state).
#
# Cette fonction retourne une clé :
#
#     "addition_operation"
#
# ou
#
#     "subtraction_operation"
#
# LangGraph regarde ensuite le dictionnaire ci-dessous :
#
# "addition_operation" -> "add_node"
# "subtraction_operation" -> "subtract_node"
#
# Les chaînes "addition_operation" et "subtraction_operation"
# sont libres.
#
# On aurait pu écrire :
#
# "banane" -> "add_node"
# "pomme" -> "subtract_node"
#
# Cela fonctionnerait aussi.
# ============================================================================

Mygraph.add_conditional_edges(
    "router",
    decide_next_node,
    {
        "addition_operation": "add_node",
        "subtraction_operation": "subtract_node"
    }
)


# ============================================================================
# Fin du graphe
# ============================================================================
# Une fois l'addition ou la soustraction terminée,
# le graphe s'arrête.
# ============================================================================

Mygraph.add_edge("add_node", END)
Mygraph.add_edge("subtract_node", END)


# ============================================================================
# Compilation
# ============================================================================
# compile() construit le graphe exécutable.
# ============================================================================

app = Mygraph.compile()


# ============================================================================
# Exécution
# ============================================================================
# invoke() crée le State initial puis le fait circuler
# de nœud en nœud jusqu'à END.
#
# Chaque nœud reçoit le même State,
# le modifie éventuellement,
# puis le retourne au nœud suivant.
# ============================================================================

initial_state = AgentState({
    "number1": 10,
    "operation": "+",
    "number2": 5
})

result = app.invoke(initial_state)

print(result["finalNumber"])



