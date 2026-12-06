
from tools.web_search import search_web
from tools.web_reader import read_webpage


def research_sources(query: str, max_results: int = 5):

    print(f"\nSearching for: {query}")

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
        print("Word count:", result["word_count"])

    return research_data


if __name__ == "__main__":

    query = "Benefits and risks of AI agents in business"

    results = research_sources(query)

    print("\n========== RESEARCH RESULTS ==========")

    for index, result in enumerate(results, start=1):

        print(f"\nSOURCE {index}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Source:", result["content_source"])
        print("Full page:", result["full_page"])

        if result["content"]:
            print("\nContent:")
            print(result["content"][:1000])
        else:
            print("No content available.")
