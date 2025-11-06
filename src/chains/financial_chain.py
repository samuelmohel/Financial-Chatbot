from __future__ import annotations
from typing import Dict, Any
from langchain_groq import ChatGroq
from langchain.schema import HumanMessage, SystemMessage
from src.config import GROQ_API_KEY, GROQ_MODEL

SYS = (
    "You are FinWise, an intelligent, multi-agent financial assistant powered by Phidata and LangChain.\n"
    "You can fetch live data, perform reasoning, and provide actionable financial advice.\n"
    "Always ensure your outputs are accurate, concise, and easy to understand for a non-technical user.\n"
    "When data is unavailable, respond transparently."
)

def macro_answer(question: str, fetched: Dict[str, Any]) -> str:
    if not GROQ_API_KEY:
        return f"{question}\n\nData: {fetched}\n\n(Provide GROQ_API_KEY to enable LLM answers.)"
    model = ChatGroq(groq_api_key=GROQ_API_KEY, model=GROQ_MODEL)
    messages = [
        SystemMessage(content=SYS),
        HumanMessage(content=f"Question: {question}\nFetchedData:\n{fetched}\nWrite a brief, source-cited answer mentioning the source names."),
    ]
    return model.invoke(messages).content
