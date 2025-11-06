from __future__ import annotations
from typing import Dict, Any
from langchain_groq import ChatGroq
from langchain.schema import HumanMessage, SystemMessage
from src.config import GROQ_API_KEY, GROQ_MODEL

SYS = (
    "You are FinWise, provide concise stock performance updates in bullet points. "
    "Mention price, daily change %, and any notable weekly trend if provided."
)

def stock_summary(ticker: str, quote: Dict[str, Any], history: Dict[str, Any] | None = None) -> str:
    if not GROQ_API_KEY:
        lp = quote.get("last_price"); pct = quote.get("percent_change")
        return f"**{ticker.upper()}** — last: {lp}, daily change: {pct:.2f}% (source: Yahoo Finance via yfinance)"
    model = ChatGroq(groq_api_key=GROQ_API_KEY, model=GROQ_MODEL)
    messages = [SystemMessage(content=SYS), HumanMessage(content=f"Ticker: {ticker}\nQuote: {quote}\nHistory: {history}")]
    return model.invoke(messages).content
