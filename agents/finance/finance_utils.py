from __future__ import annotations

from typing import Any, Dict, List

from memory.shared_memory import SharedMemory


def get_finance_summary(shared_memory: SharedMemory, currency: str = "INR") -> Dict[str, Any]:
    """Deterministically compute income, expenses, and net profit from SharedMemory."""
    events: List[Dict[str, Any]] = shared_memory.get_events("finance_events", limit=500)

    total_income = 0.0
    total_expense = 0.0
    income_items: List[Dict[str, Any]] = []
    expense_items: List[Dict[str, Any]] = []

    for ev in events:
        if ev.get("currency", currency).upper() != currency.upper():
            continue
        amount = float(ev.get("amount", 0) or 0)
        ev_type = str(ev.get("type", "")).lower()

        if ev_type == "income":
            total_income += amount
            income_items.append(ev)
        elif ev_type == "expense":
            total_expense += amount
            expense_items.append(ev)

    net_profit = round(total_income - total_expense, 2)
    margin = round((net_profit / total_income) * 100, 2) if total_income > 0 else None

    return {
        "currency": currency.upper(),
        "total_income": round(total_income, 2),
        "total_expense": round(total_expense, 2),
        "net_profit": net_profit,
        "net_profit_margin_pct": margin,
        "income_count": len(income_items),
        "expense_count": len(expense_items),
        "income_items": income_items,
        "expense_items": expense_items,
    }


def render_income_statement(summary: Dict[str, Any]) -> str:
    """Render a strict, accounting-grade P&L summary in Markdown."""
    c = summary["currency"]
    margin_str = (
        f"{summary['net_profit_margin_pct']:.2f}%"
        if summary["net_profit_margin_pct"] is not None
        else "N/A (No revenue)"
    )

    lines = [
        "### Income Statement (Verified Ledger)",
        f"| Line Item | Entries | Amount ({c}) |",
        "| :--- | :---: | ---: |",
        f"| Revenue (Income) | {summary['income_count']} | {summary['total_income']:,.2f} |",
        f"| Operating Expenses | {summary['expense_count']} | ({summary['total_expense']:,.2f}) |",
        f"| **Net Profit / (Loss)** | — | **{summary['net_profit']:,.2f}** |",
        f"| **Net Profit Margin** | — | **{margin_str}** |",
    ]

    ledger = summary["income_items"] + summary["expense_items"]
    if ledger:
        lines.extend([
            "",
            "### Recent Entries",
            f"| Date | Type | Summary | Amount ({c}) |",
            "| :--- | :--- | :--- | ---: |",
        ])
        for item in sorted(ledger, key=lambda x: x.get("date", ""), reverse=True)[:10]:
            amt = float(item.get("amount", 0) or 0)
            lines.append(
                f"| {item.get('date', '—')} | {str(item.get('type', '')).title()} "
                f"| {item.get('summary', '—')} | {amt:,.2f} |"
            )

    return "\n".join(lines)