
import requests
import trafilatura


def read_webpage(url: str, fallback_content: str = None):
    """
    Download and extract readable webpage content.

    Fallback:
    If direct webpage access fails, use content
    supplied by the Tavily search result.
    """

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=(10, 30)
        )

        response.raise_for_status()

        content = trafilatura.extract(
            response.text,
            include_comments=False,
            include_tables=True,
            favor_precision=True
        )

        if content:
            return {
                "url": url,
                "success": True,
                "content": content,
                "word_count": len(content.split()),
                "content_source": "webpage",
                "full_page": True,
                "error": None
            }

        error_message = "Could not extract readable content."

    except requests.exceptions.HTTPError as error:
        status_code = error.response.status_code
        error_message = f"HTTP error: {status_code}"

    except requests.exceptions.RequestException as error:
        status_code = None
        error_message = f"Download error: {str(error)}"

    except Exception as error:
        status_code = None
        error_message = str(error)

    # Fallback to content obtained from Tavily Search
    if fallback_content and fallback_content.strip():

        fallback_content = fallback_content.strip()

        return {
            "url": url,
            "success": True,
            "content": fallback_content,
            "word_count": len(fallback_content.split()),
            "content_source": "tavily_search",
            "full_page": False,
            "error": error_message
        }

    return {
        "url": url,
        "success": False,
        "content": None,
        "word_count": 0,
        "content_source": None,
        "full_page": False,
        "error": error_message
    }


if __name__ == "__main__":

    test_url = (
        "https://www.weforum.org/stories/"
        "emerging-technologies/ai-agents-risks-artificial-intelligence"
    )

    result = read_webpage(test_url)

    print("\nWEBPAGE READING TEST")
    print("Success:", result["success"])
    print("URL:", result["url"])
    print("Source:", result["content_source"])
    print("Full page:", result["full_page"])

    if result["success"]:
        print("Word count:", result["word_count"])
        print("\nExtracted content:\n")
        print(result["content"][:3000])
    else:
        print("Error:", result["error"])
