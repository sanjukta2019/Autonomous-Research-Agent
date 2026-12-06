
from tavily import TavilyClient
from config import TAVILY_API_KEY


def search_web(query: str, max_results: int = 5):
    """
    Search the web for research sources using Tavily.
    """

    if not TAVILY_API_KEY:
        raise ValueError("TAVILY_API_KEY is missing from .env")

    tavily = TavilyClient(api_key=TAVILY_API_KEY)

    response = tavily.search(
        query=query,
        search_depth="advanced",
        max_results=max_results,
        include_answer=False
    )

    results = []

    for item in response.get("results", []):
        results.append({
            "title": item.get("title"),
            "url": item.get("url"),
            "content": item.get("content"),
            "score": item.get("score")
        })

    return results


# 
from tools.web_search import search_web
from tools.web_reader import read_webpage


def research_sources(query: str, max_results: int = 5):

    sources = search_web(query, max_results)

    research_data = []

    for index, source in enumerate(sources, start=1):

        print(f"\nReading source {index}: {source['title']}")

        result = read_webpage(
            url=source["url"],
            fallback_content=source["content"]
        )

        research_data.append({
            "title": source["title"],
            "url": source["url"],
            "score": source["score"],
            "content": result["content"],
            "word_count": result["word_count"],
            "success": result["success"],
            "content_source": result["content_source"],
            "full_page": result["full_page"],
            "error": result["error"]
        })

        print("Success:", result["success"])
        print("Content source:", result["content_source"])

    return research_data


if __name__ == "__main__":

    query = "Benefits and risks of AI agents in business"

    results = research_sources(query)

    print("\nRESEARCH RESULTS")

    for index, result in enumerate(results, start=1):

        print(f"\nSOURCE {index}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Content source:", result["content_source"])
        print("Full page:", result["full_page"])
        print("Content:", result["content"][:1000]
              if result["content"] else "No content available")
