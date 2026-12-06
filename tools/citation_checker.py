import re

from urllib.parse import urlsplit


def check_citations(analysis: str, sources: list) -> dict:
    """
    Validate citations and source metadata in a research analysis.

    Args:
        analysis: Research analysis containing references such as [S1].
        sources: List of source dictionaries returned by research_sources().

    Returns:
        Dictionary containing citation validation results.
    """

    if not isinstance(analysis, str) or not analysis.strip():
        raise ValueError("Research analysis cannot be empty.")

    if not isinstance(sources, list) or not sources:
        raise ValueError("Research sources are required.")

    # Build the source registry.
    # Source numbering matches research_analyzer.py, which assigns
    # IDs before skipping sources without readable content.

    source_registry = {}

    for index, source in enumerate(sources, start=1):

        if not isinstance(source, dict):
            continue

        content = source.get("content")

        if not isinstance(content, str) or not content.strip():
            continue

        source_id = f"S{index}"

        source_registry[source_id] = {
            "source_id": source_id,
            "title": source.get("title"),
            "url": source.get("url"),
            "content_source": source.get("content_source"),
            "full_page": source.get("full_page")
        }

    if not source_registry:
        raise ValueError("No readable research sources available.")

    # Extract citation references such as [S1], [S2], [S10].
    # citation_pattern = r"\[S(\d+)\]"

    # citation_matches = re.findall(citation_pattern, analysis)

    # Recognize individual and grouped citations.
    citation_pattern = r"\[(S\d+(?:\s*,\s*S\d+)*)\]"

    citation_groups = re.findall(
        citation_pattern,
        analysis
    )

    citation_matches = []

    for group in citation_groups:
        citation_matches.extend(
            re.findall(r"S\d+", group)
        )

    # cited_source_ids = list(dict.fromkeys(
    #     f"S{number}" for number in citation_matches
    # ))

    cited_source_ids = list(dict.fromkeys(citation_matches))

    # Separate valid and invalid references.
    valid_citations = []
    invalid_citations = []

    for source_id in cited_source_ids:

        if source_id in source_registry:
            valid_citations.append(source_id)

        else:
            invalid_citations.append(source_id)

    # Identify sources that were never cited.
    uncited_sources = [
        source_id
        for source_id in source_registry
        if source_id not in cited_source_ids
    ]

    # Validate source metadata and URL formats.
    metadata_issues = []
    duplicate_urls = []
    seen_urls = {}

    for source_id, source in source_registry.items():

        title = source.get("title")
        url = source.get("url")

        if not isinstance(title, str) or not title.strip():
            metadata_issues.append({
                "source_id": source_id,
                "issue": "Missing or invalid source title."
            })

        if not isinstance(url, str) or not url.strip():

            metadata_issues.append({
                "source_id": source_id,
                "issue": "Missing or invalid source URL."
            })

            continue

        try:
            parsed_url = urlsplit(url.strip())

            valid_url = (
                parsed_url.scheme.lower() in {"http", "https"}
                and bool(parsed_url.hostname)
                and not any(char.isspace() for char in url)
            )

        except ValueError:
            valid_url = False

        if not valid_url:

            metadata_issues.append({
                "source_id": source_id,
                "issue": "Malformed or unsupported source URL."
            })

            continue

        normalized_url = url.strip().rstrip("/").lower()

        if normalized_url in seen_urls:

            duplicate_urls.append({
                "source_id": source_id,
                "duplicate_of": seen_urls[normalized_url],
                "url": url
            })

        else:
            seen_urls[normalized_url] = source_id

    # Determine whether citation validation passed.
    validation_passed = (
        len(invalid_citations) == 0
        and len(metadata_issues) == 0
    )

    return {
        "success": True,
        "validation_passed": validation_passed,
        "total_sources": len(source_registry),
        "total_citations": len(citation_matches),
        "unique_citations": len(cited_source_ids),
        "valid_citations": valid_citations,
        "invalid_citations": invalid_citations,
        "uncited_sources": uncited_sources,
        "metadata_issues": metadata_issues,
        "duplicate_urls": duplicate_urls,
        "error": None
    }


if __name__ == "__main__":

    test_analysis = """
    AI agents can automate repetitive business tasks [S1].

    AI agents eliminate cybersecurity risks [S9].

    AI agents may introduce security and privacy concerns [S2].
    """

    test_sources = [
        {
            "title": "AI Agents: Benefits and Risks",
            "url": "https://example.com/ai-agents",
            "content": "AI agents can automate repetitive business tasks.",
            "content_source": "web_reader",
            "full_page": True
        },
        {
            "title": "AI Security Challenges",
            "url": "https://example.com/ai-security",
            "content": "AI agents may introduce security and privacy risks.",
            "content_source": "web_reader",
            "full_page": False
        },
        {
            "title": "Business AI Research",
            "url": "https://example.com/business-ai",
            "content": "AI agents are increasingly used in business.",
            "content_source": "tavily_fallback",
            "full_page": False
        }
    ]

    result = check_citations(
        analysis=test_analysis,
        sources=test_sources
    )

    print("\n========== CITATION CHECKER TEST ==========")

    print("Execution successful:", result["success"])
    print("Validation passed:", result["validation_passed"])

    print("\n========== CITATION RESULTS ==========")

    print("Total sources:", result["total_sources"])
    print("Total citations:", result["total_citations"])
    print("Unique citations:", result["unique_citations"])

    print("Valid citations:", result["valid_citations"])
    print("Invalid citations:", result["invalid_citations"])
    print("Uncited sources:", result["uncited_sources"])

    print("\nMetadata issues:", result["metadata_issues"])
    print("Duplicate URLs:", result["duplicate_urls"])

    print("\nError:", result["error"])
