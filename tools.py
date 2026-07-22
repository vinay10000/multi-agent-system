from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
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
        

# print(web_search("recent news on students protest in india?"))
@tool
def scrape_url(url:str)->str:
    """
    Scrape the content of a given URL and return the text content.
    """
    try:
        response = requests.get(url,timeout=8,headers={"User-Agent": "Mozilla/5.0"})  # Set a timeout for the request
        response.raise_for_status()  # Raise an error for bad responses
        soup = BeautifulSoup(response.text, 'html.parser')
        # Extract text from the page
        for tag in soup(['script', 'style',"nav","footer"]):
            tag.decompose()  # Remove script and style elements
        text = soup.get_text(separator='\n', strip=True)[:10000]  # Limit to first 5000 characters
        return text
    except requests.exceptions.RequestException as e:
        return f"Error fetching the URL: {e}"

# print(scrape_url.invoke("https://www.bbc.com/future/article/20260630-is-your-tech-giving-you-phone-body"))


@tool
def weather_info(location:str) -> str:
    """
    Get current weather information for a given location.
    """
    base_url = "https://api.weatherapi.com/v1/current.json"
    params = {
        "key": os.getenv("WEATHER_API_KEY"),
        "q": location
    }
    res = requests.get(base_url,params=params,timeout=8)
    res.raise_for_status()
    data = res.json()
    loc = data["location"]
    cur = data["current"]

    return f"""
Location: {loc['name']}, {loc['region']}, {loc['country']}
Local Time: {loc['localtime']}
Temperature: {cur['temp_c']}°C
Feels Like: {cur['feelslike_c']}°C
Condition: {cur['condition']['text']}
Humidity: {cur['humidity']}%
Wind: {cur['wind_kph']} km/h {cur['wind_dir']}
Chance of Rain: {cur['chance_of_rain']}%
Visibility: {cur['vis_km']} km
"""

print(weather_info.invoke("Visakhapatnam"))