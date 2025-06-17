from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain_tavily import TavilySearch
from langchain_core.tools import Tool, tool
from typing import Literal
from dotenv import load_dotenv
import os

_ = load_dotenv('.env')

def google_search(query: str, typology : Literal['news', 'search', 'places', 'images'] = 'search') -> str:
    """
    Use this tool to answer any question about current events, recent news, famous people, places, or any information you might not know.
    If you need to search for something, use this tool. 
    """
    search = GoogleSerperAPIWrapper(type=typology, serper_api_key = os.getenv("SERPER_API_KEY"))
    result = search.run(query)
    return result


@tool(
    "TavilyWebResearch", 
    # return_direct=True, 
    parse_docstring=True
)
def tavily_search_tool(query : str, max_results : int = 5) -> str:
    """
    Performs an advanced web search using Tavily to provide up-to-date and comprehensive information. 
    It can be beneficial to perform multiple searches with different queries to obtain better results.
    Optionally, the agent can adjust the maximum number of results returned (default is 5) for queries that are particularly complex or require more extensive coverage.

    Args:
        query (str): query passed for the web research
        max_results (int, optional): Max number of results. Defaults to 5.

    Returns:
        str: The results of the web search, formatted as a string.
    """
    search = TavilySearch(max_results=max_results)
    result = search.run(query)
    return result

google_serper_web_search = Tool(
    name="GoogleSerperWebResearch",
    func=google_search,
    description=(
    """
Performs a web search using Google Serper API to provide up-to-date and comprehensive information.
This tool is generally more precise than the Tavily search tool, but it it's more expensive.
Use this tool to answer any question PRECISELY.
This tool is generally really good with current events, recent news, famous people, places, or any information you might not know.
    """
    ),
)