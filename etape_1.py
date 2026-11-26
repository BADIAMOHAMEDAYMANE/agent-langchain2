from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os
load_dotenv()
llm = ChatGoogleGenerativeAI(model=os.getenv("MODEL"), temperature=0)
messages = [
    SystemMessage(content="You are a helpful and concise coding assistant."),
    HumanMessage(content="Explain LangChain messages in one sentence."),
]
print(llm.invoke(messages).content)
calcul = llm.invoke("Combien font 48213 * 7919 ? Réponds juste le nombre.")
print(calcul.content)
