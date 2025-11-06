from __future__ import annotations
import streamlit as st
import tempfile, os
import plotly.express as px
import pandas as pd
from src.agents.controller_agent import ControllerAgent
from src.agents.advisor_agent import AdvisorAgent
from src.utils.logger import get_logger
from src.config import FINWISE_LOG_LEVEL, GROQ_API_KEY, GROQ_MODEL
from src.tools.bank_statement_tool import analyze_bank_statement
from src.utils.compare import compare_analytics
from langchain_groq import ChatGroq
from langchain.schema import SystemMessage, HumanMessage

logger = get_logger("FinWiseUI", FINWISE_LOG_LEVEL)

if "controller" not in st.session_state:
    st.session_state.controller = ControllerAgent()
if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "assistant",
        "content": "👋 Hi! I'm **FinWise**. Ask about inflation, GDP, stocks, currencies — or upload your bank statement for visual insights."
    }]
if "last_analytics" not in st.session_state:
    st.session_state.last_analytics = None

controller: ControllerAgent = st.session_state.controller

st.set_page_config(page_title="FinWise (Groq)", page_icon="💰", layout="wide")
st.title("💰 FinWise — AI Financial Assistant (Groq Edition)")
st.caption("Built with Phidata • LangChain • Groq (LLaMA 3.1 70B)")

# Sidebar: Single-file analysis & Two-file comparison
with st.sidebar:
    st.header("📂 Upload for Analysis")
    uploaded = st.file_uploader("Upload CSV/Excel", type=["csv", "xlsx", "xls"])
    st.header("🆚 Compare Two Statements")
    uploads = st.file_uploader("Upload two files", type=["csv", "xlsx", "xls"], accept_multiple_files=True, help="Select exactly two files")

    # Single-file analysis
    if uploaded:
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded.name)[1]) as tmp:
            tmp.write(uploaded.read())
            tmp_path = tmp.name
        st.info(f"Processing file: {uploaded.name}")
        with st.spinner("Analyzing spending and generating visuals..."):
            try:
                analytics = analyze_bank_statement(tmp_path)
                if "error" in analytics:
                    st.error(analytics["error"])
                else:
                    st.session_state.last_analytics = analytics
                    df_categories = pd.DataFrame(list(analytics["top_categories"].items()), columns=["Category", "Amount"])
                    df_monthly = pd.DataFrame(list(analytics["monthly_net"].items()), columns=["Month", "Net"])

                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("### 💸 Top Spending Categories (Bar)")
                        fig_bar = px.bar(df_categories, x="Category", y="Amount", color="Category", text_auto=True, title="Top Expense Categories")
                        st.plotly_chart(fig_bar, use_container_width=True)
                    with col2:
                        st.markdown("### 📆 Monthly Net Trend (Line)")
                        fig_line = px.line(df_monthly, x="Month", y="Net", markers=True, title="Monthly Net Balance Trend")
                        st.plotly_chart(fig_line, use_container_width=True)

                    st.markdown("### 🥧 Expense Share by Category (Pie)")
                    fig_pie = px.pie(df_categories, values="Amount", names="Category", title="Expense Distribution by Category")
                    fig_pie.update_traces(textinfo="percent+label")
                    st.plotly_chart(fig_pie, use_container_width=True)

                    if GROQ_API_KEY:
                        model = ChatGroq(groq_api_key=GROQ_API_KEY, model=GROQ_MODEL)
                        msg = [
                            SystemMessage(content="You are FinWise, a financial analyst. Write a short narrative insight based on category spending data."),
                            HumanMessage(content=f"Data: {df_categories.to_dict(orient='records')}. Write 3-5 bullet points describing spending concentration and possible savings tips.")
                        ]
                        ai_insight = model.invoke(msg).content
                    else:
                        ai_insight = "Connect your GROQ_API_KEY to enable AI chart insights."

                    st.markdown("### 🧠 FinWise Chart Insights")
                    st.markdown(ai_insight)

                    advisor = AdvisorAgent()
                    advice = advisor.run("Give advice based on uploaded data", {"analytics": analytics})
                    summary = f"""**Summary for {analytics['currency']}**
- Total Income: {analytics['total_income']}
- Total Expense: {analytics['total_expense']}
- Net: {analytics['net']}
**Top Expense Categories:**
"""
                    for k, v in sorted(analytics["top_categories"].items(), key=lambda x: x[1], reverse=True)[:5]:
                        summary += f"\n  - {k}: {v}"
                    summary += "\n\n**Personalized Advice:**\n" + advice
                    st.session_state.messages.append({"role": "assistant", "content": summary})
                    st.success("✅ Visual insights, narrative analysis, and personalized advice generated!")

            except Exception as e:
                st.error(f"Error analyzing file: {e}")
                logger.exception(e)
            finally:
                try: os.remove(tmp_path)
                except Exception: pass

    # Two-file comparison
    if uploads and len(uploads) == 2:
        temp_paths = []
        try:
            for up in uploads:
                with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(up.name)[1]) as tmp:
                    tmp.write(up.read())
                    temp_paths.append(tmp.name)

            st.info(f"Comparing: {uploads[0].name} ↔ {uploads[1].name}")
            with st.spinner("Computing differences..."):
                a = analyze_bank_statement(temp_paths[0])
                b = analyze_bank_statement(temp_paths[1])
                if "error" in a or "error" in b:
                    st.error(f"Errors: {a.get('error') or ''} {b.get('error') or ''}")
                else:
                    cmp = compare_analytics(a, b)
                    # KPIs
                    colA, colB, colC = st.columns(3)
                    with colA: st.metric("Net (A)", a["net"])
                    with colB: st.metric("Net (B)", b["net"])
                    with colC: st.metric("Δ Net (B-A)", cmp["net"]["delta"], f"{cmp['net']['pct']}%")

                    # Category delta chart
                    df_delta = pd.DataFrame([
                        {"Category": k, "Delta": v["delta"]} for k, v in cmp["categories"].items()
                    ]).sort_values("Delta", ascending=False)
                    st.markdown("### 🔁 Category Changes (B - A)")
                    fig_delta = px.bar(df_delta, x="Category", y="Delta", title="Category Delta (B - A)")
                    st.plotly_chart(fig_delta, use_container_width=True)

                    # Narrative with Groq (optional)
                    if GROQ_API_KEY:
                        model = ChatGroq(groq_api_key=GROQ_API_KEY, model=GROQ_MODEL)
                        msg = [
                            SystemMessage(content="You are FinWise, a financial analyst. Compare two months of spending and highlight major changes and likely causes. Provide 4-6 bullets."),
                            HumanMessage(content=f"Totals Delta: { {k: cmp[k] for k in ['total_income','total_expense','net']} }\nCategory Deltas(top10): {df_delta.head(10).to_dict(orient='records')}")
                        ]
                        narrative = model.invoke(msg).content
                    else:
                        narrative = "Connect GROQ_API_KEY to enable AI comparison narrative."

                    st.markdown("### 🧠 FinWise Comparison Narrative")
                    st.markdown(narrative)

                    # Store a short summary in chat
                    chat_sum = f"**Comparison Result**\nNet changed by {cmp['net']['delta']} ({cmp['net']['pct']}%). Biggest category shifts: "
                    top3 = df_delta.head(3).to_dict(orient='records')
                    chat_sum += ", ".join([f"{t['Category']}: {t['Delta']}" for t in top3])
                    st.session_state.messages.append({"role": "assistant", "content": chat_sum})
                    st.success("✅ Comparison complete!")

        except Exception as e:
            st.error(f"Error comparing files: {e}")
            logger.exception(e)
        finally:
            for p in temp_paths:
                try: os.remove(p)
                except Exception: pass

# Chat_history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Type your message and press Enter..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("FinWise is analyzing..."):
            try:
                # If referring to personal data
                if st.session_state.last_analytics and any(p in prompt.lower() for p in ["my last upload", "my spending", "my statement", "my analysis"]):
                    advisor = AdvisorAgent()
                    answer = advisor.run(prompt, {"analytics": st.session_state.last_analytics})
                else:
                    answer = controller.route(prompt)
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                err = f"⚠️ Error: {e}"
                st.error(err)
                st.session_state.messages.append({"role": "assistant", "content": err})
                logger.exception(e)
