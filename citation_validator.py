
import re


def validate_citations(report, sources):

    citation_pattern = (
        r"\bSources?\s+"
        r"(\d+(?:\s*(?:,\s*(?:and\s+)?|and\s+|&\s*)\d+)*)"
    )

    cited_numbers = set()

    matches = re.findall(
        citation_pattern,
        report,
        flags=re.IGNORECASE
    )

    for match in matches:
        numbers = re.findall(r"\d+", match)

        for number in numbers:
            cited_numbers.add(int(number))

    results = []

    for number in sorted(cited_numbers):

        if number < 1 or number > len(sources):

            results.append({
                "source_number": number,
                "status": "INVALID",
                "message": "Source does not exist."
            })

            continue

        source = sources[number - 1]

        if not source.get("url"):

            status = "WARNING"
            message = "Source has no URL."

        elif not source.get("content"):

            status = "WARNING"
            message = (
                "Only search snippet or no extracted content available."
            )

        else:

            status = "VALID_REFERENCE"
            message = (
                "Source reference exists and extracted content is available."
            )

        results.append({
            "source_number": number,
            "status": status,
            "message": message
        })

    return results

