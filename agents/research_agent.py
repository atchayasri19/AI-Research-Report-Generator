from tavily import TavilyClient
from dotenv import load_dotenv
import os

load_dotenv()


def research_topic(topic):

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        raise ValueError("Tavily API key is missing!")

    tavily = TavilyClient(api_key=api_key)

    response = tavily.search(
        query=topic,
        search_depth="advanced",
        max_results=5
    )

    return response["results"]