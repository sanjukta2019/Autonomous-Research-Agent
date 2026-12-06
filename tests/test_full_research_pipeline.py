
from tools.research_sources import research_sources
from agents.research_analyzer import analyze_research


def test_full_research_pipeline():

    topic = "Benefits and risks of AI agents in business"

    print("\n========== STEP 1: WEB RESEARCH ==========")

    sources = research_sources(
        query=topic,
        max_results=5
    )

    print("\nTotal sources collected:", len(sources))

    if not sources:
        print("No research sources found.")
        return

    print("\n========== STEP 2: GEMINI ANALYSIS ==========")

    result = analyze_research(
        topic=topic,
        sources=sources
    )

    print("\nAnalysis successful:", result["success"])

    if not result["success"]:
        print("Error:", result["error"])
        return

    print("Sources analyzed:", result["source_count"])

    print("\n========== FINAL RESEARCH ANALYSIS ==========\n")

    print(result["analysis"])


if __name__ == "__main__":
    test_full_research_pipeline()
