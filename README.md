<div align="center">

# 🤖 Mon agent LangChain : outils et mémoire

**Un agent IA construit pas à pas avec LangChain 1.x, LangGraph et Google Gemini : du simple appel au LLM jusqu'à un agent ReAct avec outils et mémoire de conversation.**

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-1.2-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://python.langchain.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-1.1-1C3C3C?style=for-the-badge&logo=langgraph&logoColor=white)](https://langchain-ai.github.io/langgraph/)
[![Gemini](https://img.shields.io/badge/Google_Gemini-3.5_Flash_Lite-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)](https://aistudio.google.com/)

[![Statut](https://img.shields.io/badge/statut-en_cours-orange?style=flat-square)](#-feuille-de-route)
[![Étapes](https://img.shields.io/badge/étapes-4%2F6-blue?style=flat-square)](#-les-étapes)
[![Formation](https://img.shields.io/badge/formation-Oracle_AI_Agents-F80000?style=flat-square&logo=oracle&logoColor=white)](https://education.oracle.com/)
[![Dernier commit](https://img.shields.io/github/last-commit/BADIAMOHAMEDAYMANE/langchain-agent-gemini?style=flat-square)](https://github.com/BADIAMOHAMEDAYMANE/langchain-agent-gemini/commits)
[![Taille du dépôt](https://img.shields.io/github/repo-size/BADIAMOHAMEDAYMANE/langchain-agent-gemini?style=flat-square)](https://github.com/BADIAMOHAMEDAYMANE/langchain-agent-gemini)

</div>

---

## 📌 Le projet

Ce dépôt est mon carnet de bord pendant ma **formation Oracle sur les agents IA**. Chaque fichier correspond à une étape et à un concept. On part d'un LLM seul, qui se trompe sur un simple calcul, pour arriver à un agent qui **choisit ses outils**, **les exécute** et **se souvient** de la conversation.

> 💡 **Le déclic :** interrogé seul, Gemini répond `48213 × 7919 = 381 408 747` ❌.
> Avec un outil de calcul, l'agent répond `381 798 747` ✅.
> Un LLM *prédit du texte*, alors qu'un agent *agit* grâce à ses outils.

## 🧠 Architecture

```mermaid
flowchart LR
    U([👤 Utilisateur]) -->|question| A
    subgraph A[Agent ReAct · create_agent]
        direction TB
        LLM[🧠 Gemini<br/>raisonne et choisit] -->|tool call| T[🔧 Outils Python]
        T -->|résultat| LLM
    end
    A -->|réponse| U
    M[(💾 Mémoire<br/>InMemorySaver<br/>par thread_id)] <--> A
    T --- C[calculatrice]
    T --- D[date_heure]
```

**La boucle ReAct (raisonner, puis agir) :**
1. Le LLM lit la question et décide d'appeler un outil, par exemple `calculatrice("1200 * 0.35")`.
2. LangChain **exécute la fonction Python** sur la machine. Le LLM, lui, ne fait que *demander* l'appel.
3. Le résultat revient au LLM, qui recommence ou rédige la réponse finale.

## 🗂️ Les étapes

| # | Fichier | Concept | Ce que j'ai appris |
|:-:|---------|---------|--------------------|
| 1 | [`etape_1.py`](etape_1.py) | Chat model | `SystemMessage` / `HumanMessage`, `temperature=0`, limites d'un LLM seul |
| 2 | [`outils.py`](outils.py) | Outils `@tool` | Le LLM ne voit que le **nom**, la **docstring** et le **schéma** des paramètres |
| 3 | [`etape3_agent.py`](etape3_agent.py) | Agent ReAct | `create_agent`, lecture de la trace (`Human` → `Ai` → `Tool` → `Ai`), appels d'outils parallèles |
| 4 | [`etape4_agent.py`](etape4_agent.py) | Mémoire | `InMemorySaver` + `thread_id` : une mémoire isolée par conversation |
| 5 | `rag.py` | RAG | *à venir* : embeddings et recherche dans mes documents |
| 6 | `agent.py` | Agent final | *à venir* : outils, RAG et mémoire en mode chat |

## 🚀 Installation

```bash
git clone https://github.com/BADIAMOHAMEDAYMANE/langchain-agent-gemini.git
cd langchain-agent-gemini

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env   # puis colle ta clé : https://aistudio.google.com/apikey
```

Contenu du fichier `.env` :

| Variable | Exemple | Rôle |
|----------|---------|------|
| `GOOGLE_API_KEY` | `AIza...` | Clé API Google AI Studio (gratuite) |
| `MODEL` | `gemini-3.5-flash-lite` | Modèle utilisé par tous les scripts, défini à un seul endroit |

## ▶️ Utilisation

```bash
python outils.py          # tester les outils à la main
python etape3_agent.py    # voir la boucle ReAct en action
python etape4_agent.py    # tester la mémoire sur deux conversations
```

<details>
<summary><b>Exemple de sortie : étape 4 (mémoire)</b></summary>

```text
[conv-1] You  : My name is Aymane and my budget is 1200 dirhams.
[conv-1] Agent: Hello Aymane! Got it, your budget is 1200 dirhams.

[conv-1] You  : If I spend 35% of my budget, how much is left? Also, what's my name?
[conv-1] Agent: Your name is Aymane. 35% of 1200 is 420 dirhams, leaving you with 780 dirhams.

[conv-2] You  : What's my name?
[conv-2] Agent: I don't know your name yet! What would you like me to call you?
```

`conv-1` se souvient du prénom et du budget, alors que `conv-2` est une conversation séparée qui ne sait rien.
</details>

## 🧩 Leçons apprises

- **La docstring, c'est le prompt de l'outil.** Elle doit dire *ce que fait* l'outil et surtout *quand* l'utiliser.
- **`parse_docstring=True`** exige une section `Args:` pour **chaque** paramètre, sinon une `ValueError` est levée.
- **Un agent coûte plusieurs appels au LLM par question.** La clé gratuite est limitée à 20 requêtes par jour et par modèle : une erreur `429 RESOURCE_EXHAUSTED` signifie que le quota est épuisé.
- **Les noms de modèles changent.** Une erreur `404 NOT_FOUND` signifie que le modèle n'est plus disponible : il faut définir `MODEL` à un seul endroit, dans le `.env`.
- **Lire la dernière ligne d'une trace d'erreur en premier** : c'est elle qui donne la cause.
- **`InMemorySaver` vit en RAM.** La mémoire disparaît à l'arrêt du script. En production, on utilise un checkpointer adossé à une base de données (Postgres, Oracle…).

## 🗺️ Feuille de route

- [x] Étape 1 : appeler un LLM
- [x] Étape 2 : créer des outils
- [x] Étape 3 : premier agent ReAct
- [x] Étape 4 : mémoire de conversation
- [ ] Étape 5 : RAG sur mes documents de cours
- [ ] Étape 6 : agent final interactif
- [ ] Bonus : stocker les vecteurs dans **Oracle Database 23ai (AI Vector Search)**
- [ ] Bonus : utiliser **OCI Generative AI** comme LLM

## 👤 Auteur

**Mohamed Aymane Badia**, étudiant en Data Science et IA

[![GitHub](https://img.shields.io/badge/GitHub-BADIAMOHAMEDAYMANE-181717?style=flat-square&logo=github)](https://github.com/BADIAMOHAMEDAYMANE)
