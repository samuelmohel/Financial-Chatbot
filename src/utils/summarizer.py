from __future__ import annotations
from typing import List
from langchain_groq import ChatGroq
from langchain.schema import HumanMessage, SystemMessage
from src.config import GROQ_API_KEY, GROQ_MODEL

def summarize(title: str, bullets: List[str]) -> str:
    if not GROQ_API_KEY:
        return f"{title}: " + "; ".join(bullets)
    model = ChatGroq(groq_api_key=GROQ_API_KEY, model=GROQ_MODEL)
    msgs = [
        SystemMessage(content="Summarize concisely for a non-technical audience."),
        HumanMessage(content=f"Title: {title}\nBullets:\n- " + "\n- ".join(bullets)),
    ]
    return model.invoke(msgs).content
