from crewai import Task
from agents.trader_agent import trader_agent

trade_decision = Task(
    description=(
        "Use live market data and stock performace indicators for {stock} to make a strategic trading decision. "
        "Assess the key factors such as current price, daily chnage percentage, volume trends, and recent momentum. "
        "Based on your analysis, recommend weather to **Buy**, **Sell** or **Hold** the stock."
    ),
    expected_output=(
        "A clear and confident trading recommmendation (Buy/Sell/Hold), supported by:\n "
        "- Current stock price and daily change\n"
        "- Volume and market activity observations\n"
        "- Justification for the tradng action based on techical signals or risk-reward outlook"
    ),
    agent=trader_agent
)