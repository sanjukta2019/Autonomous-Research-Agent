import json
import time

from google import genai

from config import GEMINI_API_KEY, GEMINI_MODEL


def extract_research(research_result: dict) -> dict:
    """
    Extract structured findings from completed research.
    """

    if not isinstance(research_result, dict):
        raise ValueError("research_result must be a dictionary.")

    if not research_result.get("success"):
        raise ValueError(
            "Cannot extract research from an unsuccessful research result."
        )

    topic = research_result.get("topic")
    analysis = research_result.get("analysis")
    sources = research_result.get("sources", [])

    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("Research topic cannot be empty.")

    if not isinstance(analysis, str) or not analysis.strip():
        raise ValueError("Research analysis is missing.")

    if not isinstance(sources, list):
        raise ValueError("Research sources must be a list.")

    topic = topic.strip()

    source_catalog = []

    for index, source in enumerate(sources, start=1):

        if not isinstance(source, dict):
            continue

        content = source.get("content")

        if not isinstance(content, str) or not content.strip():
            continue

        # source_catalog.append({
        #     "source_id": f"S{index}",
        #     "title": source.get("title"),
        #     "url": source.get("url"),
        #     "content_source": source.get("content_source"),
        #     "content": content
        # })


        source_catalog.append({
        "source_id": f"S{index}",
        "title": source.get("title"),
        "url": source.get("url"),
        "tavily_score": source.get("score"),
        "content_source": source.get("content_source"),
        "full_page": source.get("full_page"),
        "word_count": source.get("word_count"),
        "content": content
        })


    source_data = json.dumps(
        source_catalog,
        ensure_ascii=False,
        indent=2
    )

    prompt = f"""
You are an expert research data extraction specialist.

Convert the supplied research analysis into structured,
accurate, evidence-based JSON.

RESEARCH TOPIC:
{topic}

RESEARCH ANALYSIS:
{analysis}

AVAILABLE SOURCE REFERENCES:
{source_data}


INSTRUCTIONS:

1. Extract important research findings from the supplied research analysis.
2. Separate business benefits from business risks.
3. Extract statistics and quantitative evidence.
4. Preserve original figures, units, context and qualifications.
5. Extract practical business recommendations.
6. Identify research gaps and evidence limitations.
7. Every object in key_findings, business_benefits, business_risks, quantitative_evidence and recommendations MUST contain at least one source reference.
8. Every source reference MUST be a valid source_id listed in AVAILABLE SOURCE REFERENCES.
9. Use source IDs such as "S1", "S2" and "S3", not citation strings such as "[S1]" inside source_references.
10. Match each finding to the sources that actually support it.
11. Never invent, guess or fabricate source references.
12. Do not leave source_references empty for any extracted object.
13. If a finding cannot be supported by an available source, do not include that finding.
14. If no supported findings exist in a category, return an empty array for that category.
15. Preserve uncertainty, conflicting evidence and limitations.

16. Do not present source claims as independently verified facts.

17. Give greater evidential weight to sources with full_page=true
    than to sources containing only partial search-result content.

18. Sources with full_page=false contain incomplete content.
    Use them only for claims explicitly supported by the supplied text.
    Do not infer the contents of the complete article.

19. Do not treat a high Tavily relevance score as proof of
    source credibility or factual accuracy.

20. Do not allow partial search snippets to independently
    establish broad conclusions or complex quantitative claims.



REQUIRED JSON STRUCTURE:

{{
    "executive_summary": "Short summary",
    "key_findings": [
        {{
            "finding": "Finding description",
            "evidence": "Supporting evidence",
            "source_references": ["S1", "S2"]
        }}
    ],
    "business_benefits": [
        {{
            "benefit": "Benefit description",
            "explanation": "Explanation",
            "source_references": ["S1"]
        }}
    ],
    "business_risks": [
        {{
            "risk": "Risk description",
            "explanation": "Explanation",
            "source_references": ["S2"]
        }}
    ],
    "quantitative_evidence": [
        {{
            "claim": "Original quantitative claim",
            "figure": "Original figure or percentage",
            "qualification": "Context or limitation",
            "source_references": ["S1"]
        }}
    ],
    "recommendations": [
        {{
            "recommendation": "Recommended action",
            "reason": "Why it is recommended",
            "source_references": ["S1"]
        }}
    ],
    "research_gaps": [
        "Research gap description"
    ],
    "evidence_limitations": [
        "Evidence limitation description"
    ],
    "source_references": [
        {{
            "source_id": "S1",
            "title": "Source title",
            "url": "Source URL"
        }}
    ]
}}

All fields must be present.
Use arrays for all list fields.
Use empty arrays when no supported findings exist.
Do not create unsupported content.
"""

    client = None

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)

        # response = client.models.generate_content(
        #     model=GEMINI_MODEL,
        #     contents=prompt
        # )

        # extracted_text = response.text

        # Retry Gemini API requests for temporary failures.

        response = None

        for attempt in range(3):

            try:
                response = client.models.generate_content(
                    model=GEMINI_MODEL,
                    contents=prompt
                )

                break

            except Exception as error:

                error_message = str(error).upper()

                temporary_errors = [
                    "503",
                    "429",
                    "500",
                    "502",
                    "504",
                    "UNAVAILABLE",
                    "RESOURCE_EXHAUSTED",
                    "INTERNAL"
                ]

                is_temporary = any(
                    code in error_message
                    for code in temporary_errors
                )

                if not is_temporary or attempt == 2:
                    raise

                delay = 2 * (attempt + 1)

                print(
                    f"Gemini temporary error. "
                    f"Retrying in {delay} seconds..."
                )

                time.sleep(delay)


        if response is None:
            raise RuntimeError(
                "Gemini failed after three attempts."
            )

        extracted_text = response.text






        if not extracted_text:
            raise RuntimeError("Gemini returned an empty extraction.")

        extracted_text = extracted_text.strip()

        if extracted_text.startswith("```"):
            extracted_text = extracted_text.split("\n", 1)[1]
            extracted_text = extracted_text.rsplit("```", 1)[0]

        extracted_data = json.loads(extracted_text)

        if not isinstance(extracted_data["executive_summary"], str):
            raise ValueError("Executive summary must be a string.")

        if not extracted_data["executive_summary"].strip():
            raise ValueError("Executive summary cannot be empty.")

        # Build the list of valid source IDs.

        valid_source_ids = {
            source["source_id"]
            for source in source_catalog
        }

        # Define required schemas.

        schemas = {
            "key_findings": [
                "finding", "evidence", "source_references"
            ],
            "business_benefits": [
                "benefit", "explanation", "source_references"
            ],
            "business_risks": [
                "risk", "explanation", "source_references"
            ],
            "quantitative_evidence": [
                "claim", "figure", "qualification",
                "source_references"
            ],
            "recommendations": [
                "recommendation", "reason", "source_references"
            ]
        }

        # Validate structured objects.

        def validate_object_schema(items, field_name, required_keys):

            for index, item in enumerate(items):

                if not isinstance(item, dict):
                    raise ValueError(
                        f"{field_name}[{index}] must be a dictionary."
                    )

                for key in required_keys:

                    if key not in item:
                        raise ValueError(
                            f"Missing field '{key}' in "
                            f"{field_name}[{index}]."
                        )

                    value = item[key]

                    if key == "source_references":

                        if not isinstance(value, list):
                            raise ValueError(
                                f"{field_name}[{index}]."
                                "source_references must be a list."
                            )

                        if not value:
                            raise ValueError(
                                f"{field_name}[{index}] must have "
                                "at least one source reference."
                            )

                        for source_id in value:

                            if not isinstance(source_id, str):
                                raise ValueError(
                                    "Source IDs must be strings."
                                )

                            if source_id not in valid_source_ids:
                                raise ValueError(
                                    f"Invalid source reference "
                                    f"'{source_id}' in "
                                    f"{field_name}[{index}]."
                                )

                    else:

                        if not isinstance(value, str):
                            raise ValueError(
                                f"Field '{key}' in "
                                f"{field_name}[{index}] "
                                "must be a string."
                            )

                        if not value.strip():
                            raise ValueError(
                                f"Field '{key}' in "
                                f"{field_name}[{index}] "
                                "cannot be empty."
                            )

        # Validate all structured categories.

        for field, required_keys in schemas.items():

            validate_object_schema(
                extracted_data[field],
                field,
                required_keys
            )

        # Validate simple string arrays.

        for field in ["research_gaps", "evidence_limitations"]:

            for index, item in enumerate(extracted_data[field]):

                if not isinstance(item, str):
                    raise ValueError(
                        f"{field}[{index}] must be a string."
                    )

                if not item.strip():
                    raise ValueError(
                        f"{field}[{index}] cannot be empty."
                    )

        # Validate the source catalog.

        returned_source_ids = []

        for index, source in enumerate(
            extracted_data["source_references"]
        ):

            if not isinstance(source, dict):
                raise ValueError(
                    f"Source reference [{index}] must be a dictionary."
                )

            for field in ["source_id", "title", "url"]:

                if field not in source:
                    raise ValueError(
                        f"Missing '{field}' in source reference [{index}]."
                    )

                if not isinstance(source[field], str):
                    raise ValueError(
                        f"Source field '{field}' must be a string."
                    )

                if not source[field].strip():
                    raise ValueError(
                        f"Source field '{field}' cannot be empty."
                    )

            source_id = source["source_id"]

            if source_id not in valid_source_ids:
                raise ValueError(
                    f"Invalid source catalog ID: {source_id}"
                )

            if source_id in returned_source_ids:
                raise ValueError(
                    f"Duplicate source catalog ID: {source_id}"
                )

            returned_source_ids.append(source_id)

        # Ensure no available sources are omitted.

        if set(returned_source_ids) != valid_source_ids:
            raise ValueError(
                "Returned source catalog does not match "
                "the available source catalog."
            )










        def validate_references(items, field_name):

            for index, item in enumerate(items):

                if not isinstance(item, dict):
                    raise ValueError(
                        f"{field_name}[{index}] must be a dictionary."
                    )

                references = item.get("source_references")

                if not isinstance(references, list):
                    raise ValueError(
                        f"{field_name}[{index}] must contain "
                        "a source_references list."
                    )

                for source_id in references:

                    if source_id not in valid_source_ids:
                        raise ValueError(
                            f"Invalid source reference '{source_id}' "
                            f"in {field_name}[{index}]."
                        )

        structured_fields = [
            "key_findings",
            "business_benefits",
            "business_risks",
            "quantitative_evidence",
            "recommendations"
        ]

        for field in structured_fields:
            validate_references(
                extracted_data[field],
                field
            )

        # Validate the source reference catalog.

        for source in extracted_data["source_references"]:

            if not isinstance(source, dict):
                raise ValueError(
                    "Each source reference must be a dictionary."
                )

            source_id = source.get("source_id")

            if source_id not in valid_source_ids:
                raise ValueError(
                    f"Invalid source catalog ID: {source_id}"
                )

        return {
            "success": True,
            "topic": topic,
            "model": GEMINI_MODEL,
            "source_count": len(source_catalog),
            "extraction": extracted_data,
            "error": None
        }

    except Exception as error:
        return {
            "success": False,
            "topic": topic,
            "model": GEMINI_MODEL,
            "source_count": len(source_catalog),
            "extraction": None,
            "error": str(error)
        }

    finally:
        if client is not None:
            client.close()


