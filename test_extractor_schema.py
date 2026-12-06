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

            if not isinstance(item[key], str) and key != "source_references":
                raise ValueError(
                    f"Field '{key}' in {field_name}[{index}] "
                    "must be a string."
                )


print("\nTEST 1: Valid business benefit")

validate_object_schema(
    [
        {
            "benefit": "Improved productivity",
            "explanation": "Automates repetitive work",
            "source_references": ["S1"]
        }
    ],
    "business_benefits",
    ["benefit", "explanation", "source_references"]
)

print("PASSED")


print("\nTEST 2: Missing required field")

try:

    validate_object_schema(
        [
            {
                "benefit": "Improved productivity",
                "source_references": ["S1"]
            }
        ],
        "business_benefits",
        ["benefit", "explanation", "source_references"]
    )

except ValueError as error:
    print("PASSED:", error)


print("\nTEST 3: Incorrect field type")

try:

    validate_object_schema(
        [
            {
                "benefit": 123,
                "explanation": "Automates work",
                "source_references": ["S1"]
            }
        ],
        "business_benefits",
        ["benefit", "explanation", "source_references"]
    )

except ValueError as error:
    print("PASSED:", error)
