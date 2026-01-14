from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from tavily import TavilyClient

tavily = TavilyClient()

@tool
def search(query: str) -> str:
    """
    Tool that searches over the internet for use cases of AI Agent
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)

llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    max_retries=6, # Crucial for handling temporary "exhaustion"
    thinking_level="minimal" # Reduces latency and cost
    )
tools = [search]
agent = create_agent(model=llm,tools=tools)


def main():
    print("Hello from search-agent-gist!")
    result = agent.invoke({"messages":HumanMessage(content="Provide some examples regarding the practical applications of AI agents")})
    print(result)

if __name__ == "__main__":
    main()