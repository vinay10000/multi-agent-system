from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def web_search(query:str) ->str:
    """
    Perform a web search using Tavily API and return the results. search web for recent and reliable info of the topic. Returns Titles,URLs, and Snippets.
    """
    res = tavily.search(query=query, max_results=5)
    # return res
    out = []
    for r in res["results"]:
        out.append(f"[bold blue] Title: {r['title']}[/bold blue]\n URL: {r['url']}\n Snippet: {r['content']}\n")
    return "\n".join(out)
        

print(web_search("recent news on students protest in india?"))