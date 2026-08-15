from typing  import TypedDict
from pydantic import BaseModel

"""
Note: TypeDict n'influence pas l'exécution du code Python, mais il est utilisé pour la vérification de type 
avec des outils comme mypy ou Pyright. Pour quand meme lancer une erreur de type, 
on peut utiliser Pydantic pour valider les types à l'exécution.
VS Code : ❌ « age devrait être un int. »
mypy : ❌ « Incompatible types. »
Python : 😎 « Pas de problème, j'exécute quand même. »"""

class Elite(TypedDict, total=True):
    habit: str
    nom: str
    age: int
    
p: Elite={"habit":"consistency","nom" :"Diamil", "age" :"hello"}
p['nom']="hi"+p['nom']
print(p)