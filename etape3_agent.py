from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from outils import calculatrice, date_heure
import os 

load_dotenv()

llm = ChatGoogleGenerativeAI(model=os.getenv("MODEL"), temperature=0)

agent = create_agent(
    model=llm,
    tools=[calculatrice, date_heure],
    system_prompt="You are a helpful assistant.",
)

question = "What time is it in Paris, and what is 48213 * 7919?"
result = agent.invoke({"messages": [{"role": "user", "content": question}]})

# Affiche TOUTE la conversation, pas seulement la réponse finale
for msg in result["messages"]:
    msg.pretty_print()