from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from outils import calculatrice, date_heure
import os

load_dotenv()

llm = ChatGoogleGenerativeAI(model=os.getenv("MODEL"), temperature=0)

agent = create_agent(
    model=llm,
    tools=[calculatrice, date_heure],
    system_prompt="You are a helpful assistant. ALWAYS use the calculatrice tool for calculations, never compute in your head",
    checkpointer=InMemorySaver(),          # la mémoire
)


def demander(texte, thread):
    config = {"configurable": {"thread_id": thread}}
    result = agent.invoke({"messages": [{"role": "user", "content": texte}]}, config)
    print(f"[{thread}] You  : {texte}")
    print(f"[{thread}] Agent: {result['messages'][-1].text}\n")


demander("My name is Aymane and my budget is 1200 dirhams.", "conv-1")
demander("If I spend 35% of my budget, how much is left? Also, what's my name?", "conv-1")
demander("What's my name?", "conv-2")
demander("What do you think?", "conv-2")

for msg in agent.get_state({"configurable": {"thread_id": "conv-1"}}).values["messages"]:
    msg.pretty_print()