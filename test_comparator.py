from agents.researcher import conduct_research
from agents.extractor import extract_research
from agents.comparator import compare_research

topic = "Benefits and risks of AI agents in business"

print("\nSTEP 1: CONDUCTING RESEARCH")

research_result = conduct_research(
    topic,
    max_tasks=3,
    max_results_per_task=3
)

print("Research successful:", research_result.get("success"))

if not research_result.get("success"):
    print("Research error:", research_result.get("error"))
    raise SystemExit(1)

print("\nSTEP 2: EXTRACTING STRUCTURED FINDINGS")

extraction_result = extract_research(research_result)

print("Extraction successful:", extraction_result.get("success"))

if not extraction_result.get("success"):
    print("Extraction error:", extraction_result.get("error"))
    raise SystemExit(1)

print("Sources:", extraction_result.get("source_count"))

print("\nSTEP 3: COMPARING RESEARCH EVIDENCE")

comparison_result = compare_research(extraction_result)

print("Comparison successful:", comparison_result.get("success"))

if not comparison_result.get("success"):
    print("Comparison error:", comparison_result.get("error"))
    raise SystemExit(1)

comparison = comparison_result["comparison"]

print("\nCOMPARISON SUMMARY")
print("Topic:", comparison_result["topic"])
print("Sources:", comparison_result["source_count"])
print("Agreements:", len(comparison["agreements"]))
print("Disagreements:", len(comparison["disagreements"]))
print("Evidence assessments:", len(comparison["evidence_assessment"]))
print("Source comparisons:", len(comparison["source_comparison"]))
print("Unresolved questions:", len(comparison["unresolved_questions"]))

print("\nOVERALL ASSESSMENT")
print(comparison["overall_assessment"])

print("\nPIPELINE TEST COMPLETED SUCCESSFULLY")
