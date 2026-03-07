import os
from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
#from tavily import TavilyClient
from langchain_tavily import TavilySearch
from typing import List
from pydantic import BaseModel,Field

class Source(BaseModel):
    """Scheme for a source used by the Agent"""
    url:str = Field(description="URL of the source")

class AgentResponse(BaseModel):
    """Scheme for the response of the Agent with answer and sources"""
    answer:str = Field(description="The agents answer to the query")
    sources:List[Source] = Field(default_factory=list,description="List of sources used to generate the answer")


#tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
def main():
    print("Hello from langchain-course!")
    # result = agent.invoke({"messages": [HumanMessage(content="What is the wether today at Gudur Andhrapradesh today i.e 7 MArch 2026")]})
    result = agent.invoke({"messages": [HumanMessage(content="Give me job openings from LinkedIn for Senior Lead Software Engineer in Bangalore/Chennai ")]})
    # result = agent.invoke({"messages": [HumanMessage(content="What is the status of Ongoing War between US,Israel and Iran.Give a detailed summary over the last 6 days")]})
    print(result)

# @tool
# def search(query: str) -> str:
#     """
#     Tool that searches over internet
#     Args:
#         query: The query to search for
#     Returns:
#         The search results  
#     """
#     print(f"Searching for {query}...")  
#     return tavily.search(query=query)

llm = ChatOpenAI(model="gpt-5")
tools = [TavilySearch()]
agent = create_agent(llm,tools,response_format=AgentResponse)

if __name__ == "__main__":
    main()
