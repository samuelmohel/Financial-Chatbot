from __future__ import annotations
from phi.agent import Assistant
from src.tools.bank_statement_tool import analyze_bank_statement
from src.chains.advice_chain import advice_from_statement

class FinanceAgent:
    def __init__(self) -> None:
        self.assistant = Assistant(name="FinanceAgent", tools=[analyze_bank_statement], show_tool_calls=True)

    def run(self, query: str) -> str:
        path = None
        for tok in query.split():
            if "/" in tok or tok.lower().endswith((".csv", ".xlsx", ".xls")):
                path = tok.strip()
                break
        if not path:
            return "Please provide a path to your CSV/Excel, e.g., data/sample_bank_statement.csv"
        analytics = analyze_bank_statement(path)
        if "error" in analytics:
            return f"Error: {analytics['error']}"
        lines = []
        lines.append(f"**Summary for {analytics['currency']}**")
        lines.append(f"- Total Income: {analytics['total_income']}")
        lines.append(f"- Total Expense: {analytics['total_expense']}")
        lines.append(f"- Net: {analytics['net']}")
        lines.append("**Top Expense Categories:**")
        for k, v in sorted(analytics["top_categories"].items(), key=lambda x: x[1], reverse=True)[:5]:
            lines.append(f"  - {k}: {v}")
        if analytics["recurring"]:
            lines.append("**Potential Recurring Expenses:**")
            for r in analytics["recurring"][:5]:
                lines.append(f"  - {r['description']} x{r['times']} ≈ {r['avg_amount']}")
        lines.append("**Monthly Net:**")
        for m, v in analytics["monthly_net"].items():
            lines.append(f"  - {m}: {v}")
        advice = advice_from_statement(analytics)
        lines.append("\n**Advice for Next Month:**\n" + advice)
        lines.append("\n_Sources: Your uploaded statement; analytics computed locally._")
        return "\n".join(lines)
