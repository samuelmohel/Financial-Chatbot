from __future__ import annotations
from typing import Dict, Any
from langchain_groq import ChatGroq
from langchain.schema import HumanMessage, SystemMessage
from src.config import GROQ_API_KEY, GROQ_MODEL

SYS = (
    "You are FinWise, a pragmatic financial coach. Provide 4-6 actionable recommendations "
    "based on spending analytics. Be specific and quantify potential savings where possible."
)

def advice_from_statement(analytics: Dict[str, Any]) -> str:
    if not GROQ_API_KEY:
        tips = [
            "Review recurring subscriptions and cancel unused ones.",
            "Set a weekly groceries budget based on the 'Groceries' category total.",
            "Negotiate bills (internet, utilities) to reduce monthly costs.",
            "Allocate a fixed amount to savings immediately after income arrives.",
        ]
        return "- " + "\n- ".join(tips)
    model = ChatGroq(groq_api_key=GROQ_API_KEY, model=GROQ_MODEL)
    messages = [SystemMessage(content=SYS), HumanMessage(content=f"Analytics:\n{analytics}\nCreate a concise advice list.")]
    return model.invoke(messages).content
