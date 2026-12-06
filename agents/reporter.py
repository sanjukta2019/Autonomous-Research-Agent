
import re
from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL


REQUIRED_HEADINGS = [
    "Executive Summary",
    "Research Findings",
    "Business Benefits",
    "Business Risks",
    "Quantitative Evidence",
    "Evidence Comparison",
    "Evidence Strength Assessment",
    "Source Comparison",
    "Recommendations",
    "Research Gaps",
    "Evidence Limitations",
    "Unresolved Questions",
    "Sources",
]


def validate_report(report: str, sources: list) -> tuple:
    """Validate report structure, readable formatting, and source citations."""

    if not isinstance(report, str) or not report.strip():
        return False, "Report is empty."

    # Check required headings.
    for heading in REQUIRED_HEADINGS:
        pattern = rf"^#+\s+.*{re.escape(heading)}.*$"
        if not re.search(pattern, report, re.IGNORECASE | re.MULTILINE):
            return False, f"Report is missing heading: {heading}"

    # Reject JSON code blocks.
    if re.search(r"```(?:json)?\s*\{", report, re.IGNORECASE):
        return False, "Report still contains JSON code blocks."

    # Reject obvious JSON-only section output.
    if re.search(r'"\s*(findings|recommendations|research_gaps|'
                 r'evidence_limitations|agreements|disagreements|'
                 r'assessments|sources|unresolved_questions)"\s*:',
                 report):
        return False, "Report contains JSON-style section data."

    # Check that every source is cited somewhere in the report.
    missing_sources = []

    for index, source in enumerate(sources, start=1):
        source_id = f"S{index}"
        if not re.search(rf"\[{source_id}\]", report):
            missing_sources.append(source_id)

    if missing_sources:
        return False, (
            "Report is missing source citations: "
            + ", ".join(missing_sources)
        )

    return True, None


def generate_report(
    topic: str,
    research_result: dict,
    extraction_result: dict,
    comparison_result: dict,
) -> dict:
    """Generate a readable Markdown research report."""

    if not topic or not isinstance(topic, str):
        return {
            "success": False,
            "error": "A valid research topic is required."
        }

    if not isinstance(research_result, dict) or not research_result.get("success"):
        return {
            "success": False,
            "error": "Research result is invalid or unsuccessful."
        }

    if not isinstance(extraction_result, dict) or not extraction_result.get("success"):
        return {
            "success": False,
            "error": "Extraction result is invalid or unsuccessful."
        }

    if not isinstance(comparison_result, dict) or not comparison_result.get("success"):
        return {
            "success": False,
            "error": "Comparison result is invalid or unsuccessful."
        }

    sources = research_result.get("sources", [])

    if not sources:
        return {
            "success": False,
            "error": "No research sources are available."
        }

    source_catalog = "\n".join(
        f"[S{i}] {source.get('title', 'Untitled source')} - "
        f"{source.get('url', 'URL unavailable')}"
        for i, source in enumerate(sources, start=1)
    )

    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = f"""
You are an expert research report writer.

Write a complete, professional research report on:

{topic}

RESEARCH ANALYSIS:
{research_result.get('analysis', '')}

STRUCTURED RESEARCH FINDINGS:
{extraction_result}

EVIDENCE COMPARISON:
{comparison_result}

AVAILABLE SOURCES:
{source_catalog}

MANDATORY REPORT STRUCTURE:

# Research Report: {topic}

## 1. Executive Summary

Write concise, evidence-based paragraphs summarizing the research.

## 2. Research Findings

Use normal paragraphs and bullet points.
Explain the major findings, their significance, and supporting evidence.

## 3. Business Benefits

Use readable bullet points with explanations and source citations.

## 4. Business Risks

Use readable bullet points with explanations and source citations.

## 5. Quantitative Evidence

Present quantitative evidence using the existing readable format:
- State the metric or claim.
- Give the numerical value.
- Explain what it measures.
- Include the relevant source citation.

## 6. Evidence Comparison

Use normal paragraphs and bullet points.
Explain where sources agree and where they disagree.
Do not output JSON.

## 7. Evidence Strength Assessment

Use normal paragraphs and bullet points.
Explain which claims have strong, moderate, or weak evidence.
Discuss reliability, methodology, and limitations.
Do not output JSON.

## 8. Source Comparison

Use normal paragraphs and bullet points.
Compare source credibility, relevance, evidence contribution, and limitations.
Do not output JSON.

## 9. Recommendations

Use a numbered list.
For each recommendation, explain the action, rationale, and priority.
Include source citations where supported.

## 10. Research Gaps

Use normal bullet points.
Explain what evidence or research is missing and why it matters.

## 11. Evidence Limitations

Use normal bullet points.
Discuss partial source extraction, source bias, sample limitations,
forecast uncertainty, and lack of independent verification where applicable.

## 12. Unresolved Questions

Use normal bullet points.
Explain important questions that the available evidence cannot yet answer.

## 13. Sources

List every source using its source identifier, title, and URL.

IMPORTANT FORMATTING RULES:

1. Use normal Markdown paragraphs, headings, and bullet points.
2. NEVER output JSON.
3. NEVER use JSON objects or arrays.
4. NEVER use ```json code blocks.
5. Do not print field names such as "source_references", "confidence",
   "limitations", or "unresolved_questions" as JSON properties.
6. Convert structured research data into natural, readable prose.
7. Preserve the Quantitative Evidence section's readable format.
8. Cite factual claims using the exact notation [S1], [S2], etc.
9. Use only source identifiers from the supplied source list.
10. Do not invent evidence, statistics, or source claims.
11. Do not claim that sources agree if the evidence does not establish agreement.
12. Include all source identifiers at least once in the report.
13. Clearly distinguish measured results from estimates and predictions.
14. Do not invent limitations when none are supported by the available evidence.

Return only the completed Markdown report.
"""

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )

        report = response.text or ""

        is_valid, error = validate_report(report, sources)

        if not is_valid:
            # One corrective generation attempt.
            correction_prompt = f"""
The following report failed validation:

{error}

Rewrite the report as normal Markdown prose.
Do not use JSON or JSON code blocks.
Include all required report headings.
Include every source citation from S1 through S{len(sources)} at least once.
Preserve the Quantitative Evidence section.

Previous report:
{report}

Return only the corrected report.
"""

            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=correction_prompt,
            )

            report = response.text or ""

            is_valid, error = validate_report(report, sources)

            if not is_valid:
                return {
                    "success": False,
                    "error": error,
                    "report": report,
                }

        return {
            "success": True,
            "topic": topic,
            "model": GEMINI_MODEL,
            "source_count": len(sources),
            "report": report,
            "error": None,
        }

    except Exception as exc:
        return {
            "success": False,
            "error": str(exc),
        }
