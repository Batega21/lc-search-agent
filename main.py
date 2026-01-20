from typing import List

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch


class Source(BaseModel):
    """Schema for a source returned by the search tool."""

    url: str = Field(..., description="The URL of the source")


#  Structured response schema for the agent
class AgentResponse(BaseModel):
    """Schema for the agent's response including sources."""

    answer: str = Field(..., description="The main answer provided by the agent")
    sources: List[Source] = Field(
        default_factory=list, description="List of sources used to generate the answer"
    )


llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    max_retries=6,  # Crucial for handling temporary "exhaustion"
    thinking_level="minimal",  # Reduces latency and cost
)
tools = [TavilySearch()]
agent = create_agent(
    model=llm,
    tools=tools,
    response_format=AgentResponse,
)


def main():
    print("Hello from search-agent-gist!")
    result = agent.invoke(
        {
            "messages": HumanMessage(
                content="Provide some examples regarding the practical applications of AI agents"
            )
        }
    )
    print(result)


if __name__ == "__main__":
    main()
