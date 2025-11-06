from __future__ import annotations
from src.agents.knowledge_agent import KnowledgeAgent
from src.agents.market_agent import MarketAgent
from src.agents.currency_agent import CurrencyAgent
from src.agents.finance_agent import FinanceAgent
from src.agents.advisor_agent import AdvisorAgent

SYSTEM_PROMPT = (
    "You are FinWise, an intelligent, multi-agent financial assistant powered by Phidata and LangChain.\n"
    "You can fetch live data, perform reasoning, and provide actionable financial advice.\n"
    "Always ensure your outputs are accurate, concise, and easy to understand for a non-technical user.\n"
    "When data is unavailable, respond transparently."
)

class ControllerAgent:
    def __init__(self) -> None:
        self.knowledge = KnowledgeAgent()
        self.market = MarketAgent()
        self.currency = CurrencyAgent()
        self.finance = FinanceAgent()
        self.advisor = AdvisorAgent()

    def route(self, query: str) -> str:
        q = query.lower()
        if any(k in q for k in ["convert", "currency", "exchange rate"]):
            return self.currency.run(query)
        if any(k in q for k in ["stock", "quote", "ticker", "perform", "ytd", "weekly"]) or len(q.split())<=3:
            return self.market.run(query)
        if any(k in q for k in ["gdp", "inflation", "interest", "policy rate", "macro", "economy"]):
            return self.knowledge.run(query)
        if any(k in q for k in ["statement", "spending", "expenses", "csv", "xlsx", "xls"]):
            return self.finance.run(query)
        if any(k in q for k in ["advice", "recommend", "save", "budget"]):
            return self.advisor.run(query)
        return self.knowledge.run(query)
