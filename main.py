from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
# from tavily import TavilyClient

# tavily = TavilyClient()

# @tool
# def search (query: str) -> str:
#     """
#     Tool that searches over inernet
#     Args:
#         query (str): The search query.
#     Returns:
#         str: The search results.
#     """
#     print(f"Searching for: {query}")
#     return tavily.search(query=query)

from langchain_tavily import TavilySearch



llm = ChatOpenAI(model="gpt-6.2-sol")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from search-agent!")
    result = agent.invoke({"messages": HumanMessage(content="search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details?")})
    print(f"Agent result: {result}")


if __name__ == "__main__":
    main()
