from crewai import Agent, LLM

from tools.stock_research_tool import get_stock_price

# initialize the llm

llm = LLM(
    model = "groq/llama-3.3-70b-versatile",
    temperature=0.0
)

analyst_agent = Agent(
    role= "Financial Market Analyst",
    goal= ("Perform in-depth evaluations of publically traded stocks using real-time data, "
           "identifying trends, performance insights, and key financual signal to support decision-making."),
    backstory=("You are a veteran financial analyst with deep experience in interpreting the stock market data, "
               "technical trends, and fundamentals. You specialize in producing well-structured reports that evaluate "
               "stock performances using live market indicators."),
    llm = llm,
    tools = [get_stock_price],
    verbose=True
)