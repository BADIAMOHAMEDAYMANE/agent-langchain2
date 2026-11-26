import ast
import operator
from datetime import datetime
from zoneinfo import ZoneInfo

from langchain_core.tools import tool

# --- Outil 1 : calculatrice sûre (pas d'eval() sur du texte arbitraire) -------
_OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
    ast.USub: operator.neg,
}


def _eval(noeud):
    if isinstance(noeud, ast.Constant) and isinstance(noeud.value, (int, float)):
        return noeud.value
    if isinstance(noeud, ast.BinOp) and type(noeud.op) in _OPS:
        return _OPS[type(noeud.op)](_eval(noeud.left), _eval(noeud.right))
    if isinstance(noeud, ast.UnaryOp) and type(noeud.op) in _OPS:
        return _OPS[type(noeud.op)](_eval(noeud.operand))
    raise ValueError("Expression non autorisée")


@tool
def calculatrice(expression: str) -> str:
    """Calcule une expression mathématique exacte, ex: '48213 * 7919' ou '(15 + 3) / 4'.
    Utilise cet outil pour TOUT calcul numérique au lieu de calculer de tête."""
    try:
        return str(_eval(ast.parse(expression, mode="eval").body))
    except Exception as e:
        return f"Erreur de calcul : {e}"


# --- Outil 2 : date et heure ------------------------------------------------
@tool
def date_heure(fuseau: str = "Africa/Casablanca") -> str:
    """Donne la date et l'heure actuelles dans un fuseau horaire IANA
    (ex: 'Africa/Casablanca', 'Europe/Paris', 'America/New_York')."""
    try:
        return datetime.now(ZoneInfo(fuseau)).strftime("%A %d %B %Y, %H:%M (%Z)")
    except Exception:
        return f"Fuseau inconnu : {fuseau}"


if __name__ == "__main__":
    # On peut appeler un outil à la main, comme le fera l'agent.
    print(calculatrice.name, "->", calculatrice.description)
    print(calculatrice.invoke({"expression": "48213 * 7919"}))
    print(date_heure.invoke({"fuseau": "Europe/Paris"}))
    print("Schéma envoyé au LLM :", calculatrice.args)
