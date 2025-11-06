# FinWise — Agentic Financial Chatbot (Groq + Streamlit)

FinWise is a multi-agent, production-ready AI financial assistant that:
- Answers global macroeconomic questions (GDP, inflation, interest rates).
- Provides up-to-date stock market data and summaries.
- Converts currencies in real time.
- Analyzes bank statements (CSV/Excel), visualizes trends, and offers personalized advice.
- Compares two statements (MoM deltas).

## ✨ Tech Stack
- Python 3.11+
- Phidata (agent orchestration)
- LangChain + langchain-groq (LLM via Groq)
- Streamlit (UI)
- pandas, yfinance, requests
- plotly (charts)
- pytest (tests), pre-commit (quality)

## 🚀 Quickstart
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # add your GROQ_API_KEY
streamlit run src/app_streamlit.py
```

Open http://localhost:8501

## 🧩 Capabilities
- **Currency:** `Convert 500 USD to NGN`
- **Stocks:** `How did TSLA perform this week?`
- **Macro:** `What's the inflation rate in GB this year?`
- **Spending:** Upload CSV/XLSX; get charts + advice.
- **Compare:** Upload two files to compare month-over-month results.

## 🐳 Docker (Optional)
```bash
docker build -t finwise .
docker run --env-file .env -p 8501:8501 finwise
```

## 🧪 Tests
```bash
pytest -q
```

## 🔒 Env Vars
- `GROQ_API_KEY` (required for LLM features)
- `GROQ_MODEL` (default: llama-3.1-70b-versatile)
- `TRADING_ECON_API_KEY` (optional)
- `WORLD_BANK_API_BASE` (default set)

## 📝 Notes
World Bank API is open; yfinance is best-effort; TradingEconomics expands coverage for policy rates.
