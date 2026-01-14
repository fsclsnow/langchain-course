import os

from dotenv import load_dotenv
#from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
#from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from tavily import TavilyClient
from langchain_tavily import TavilySearch
from typing import List
from pydantic import BaseModel, Field

load_dotenv()
tavily = TavilyClient()

@tool    
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for: {query}")
    #return "Weather in Tokyo is Sunny"        
    return tavily.search(query=query)

class Source(BaseModel):
    """Schema for a source used by the agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    answer: str = Field(description="Thr agent's answer to the query")
    sources: List[Source] = Field(
        default_factory=list, description="List of sources used to generate the answer"
    )

model_name = "xiaomi/mimo-v2-flash:free" #"MiMo-V2-Flash"
    # llm = ChatOllama(temperature=0, model="gemma3:270m")
    # llm = ChatOpenAI(temperature=0, model="gpt5")
llm = ChatOpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1",
        model=model_name,
        # default_headers={
        #     "HTTP-Referer": os.getenv("YOUR_SITE_URL"),  # Optional. Site URL for rankings on openrouter.ai.
        #     "X-Title": os.getenv("YOUR_SITE_NAME"),  # Optional. Site title for rankings on openrouter.ai.
        # }
    )

#tools = [search]
tools = [TavilySearch()]
agent = create_agent(model=llm,tools=tools)
#agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from langchain-course!")
    #result = agent.invoke({"messages": HumanMessage(content="What is the weather in Tokyo?")})
    result1 = agent.invoke({"messages": HumanMessage(content="search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details")})
    print(result1)

if __name__ == "__main__":
    main()
