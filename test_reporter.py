
from agents.researcher import conduct_research
from agents.extractor import extract_research
from agents.comparator import compare_research
from agents.reporter import generate_report
from agents.evaluator import evaluate_research

topic = "Benefits and risks of AI agents in business"

print("\nSTEP 1: RESEARCH")

research_result = conduct_research(
    topic,
    max_tasks=3,
    max_results_per_task=3
)

if not research_result.get("success"):
    print("Research failed:", research_result.get("error"))
    raise SystemExit(1)

print("Research successful")

print("\nSTEP 2: EXTRACTION")

extraction_result = extract_research(research_result)

if not extraction_result.get("success"):
    print("Extraction failed:", extraction_result.get("error"))
    raise SystemExit(1)

print("Extraction successful")

print("\nSTEP 3: COMPARISON")

comparison_result = compare_research(extraction_result)

if not comparison_result.get("success"):
    print("Comparison failed:", comparison_result.get("error"))
    raise SystemExit(1)

print("Comparison successful")

print("\nSTEP 4: REPORT GENERATION")

report_result = generate_report(
    topic,
    research_result,
    extraction_result,
    comparison_result
)

if not report_result.get("success"):
    print("Report failed:", report_result.get("error"))
    raise SystemExit(1)

print("Report generated successfully")
print("Sources:", report_result["source_count"])

print("\n========== FINAL RESEARCH REPORT ==========\n")
print(report_result["report"])


print("\nSTEP 5: RESEARCH EVALUATION")

evaluation_result = evaluate_research(
    research_result,
    extraction_result,
    comparison_result,
    report_result
)

if not evaluation_result.get("success"):
    print("Evaluation failed:", evaluation_result.get("error"))
    raise SystemExit(1)

evaluation = evaluation_result["evaluation"]

print("\nEvaluation successful")

print("\n========== EVALUATION SUMMARY ==========")
print(evaluation["evaluation_summary"])

print("\n========== DIMENSION SCORES ==========")

for item in evaluation["dimension_scores"]:
    print(
        f"{item['dimension']}: "
        f"{item['score']}/5"
    )
    print(f"Reason: {item['reason']}\n")

print("Overall Score:", evaluation["overall_score"], "/ 5")

print("\n========== STRENGTHS ==========")
for item in evaluation["strengths"]:
    print("-", item)

print("\n========== WEAKNESSES ==========")
for item in evaluation["weaknesses"]:
    print("-", item)

print("\n========== CRITICAL ISSUES ==========")
for item in evaluation["critical_issues"]:
    print("-", item)

print("\n========== IMPROVEMENT RECOMMENDATIONS ==========")
for item in evaluation["improvement_recommendations"]:
    print("-", item)

print("\n========== VERIFICATION NEEDED ==========")
for item in evaluation["verification_needed"]:
    print("-", item)

print("\n========== CITATION AUDIT ==========")
print(evaluation_result["citation_audit"])

print("\n========== COMPLETE RESEARCH PIPELINE SUCCESSFUL ==========")