def validate_references(items, field_name, valid_source_ids):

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


valid_sources = {"S1", "S2", "S3"}

print("\nTEST 1: Valid source references")

validate_references(
    [
        {
            "finding": "AI agents improve productivity.",
            "source_references": ["S1", "S2"]
        }
    ],
    "key_findings",
    valid_sources
)

print("PASSED")


print("\nTEST 2: Invalid source reference")

try:

    validate_references(
        [
            {
                "finding": "Unsupported finding.",
                "source_references": ["S1", "S15"]
            }
        ],
        "key_findings",
        valid_sources
    )

except ValueError as error:

    print("PASSED:", error)


print("\nTEST 3: Missing source references")

try:

    validate_references(
        [
            {
                "finding": "Missing citation."
            }
        ],
        "key_findings",
        valid_sources
    )

except ValueError as error:

    print("PASSED:", error)