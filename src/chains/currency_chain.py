from __future__ import annotations
from typing import Dict, Any
from langchain_groq import ChatGroq
from langchain.schema import HumanMessage, SystemMessage
from src.config import GROQ_API_KEY, GROQ_MODEL

SYS = "You are FinWise. Format currency conversions clearly with rate and date if available."

def currency_summary(req: Dict[str, Any], result: Dict[str, Any]) -> str:
    if not GROQ_API_KEY:
        if "error" in result:
            return f"Conversion error: {result['error']}"
        return (f"{req['amount']} {req['from']} → {req['to']} = {result.get('result')} "
                f"(rate: {result.get('rate')}, date: {result.get('date')})")
    model = ChatGroq(groq_api_key=GROQ_API_KEY, model=GROQ_MODEL)
    messages = [SystemMessage(content=SYS), HumanMessage(content=f"Request: {req}\nResult: {result}\nRespond succinctly.")]
    return model.invoke(messages).content
