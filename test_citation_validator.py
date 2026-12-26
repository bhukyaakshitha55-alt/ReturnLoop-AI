
from citation_validator import validate_citations

test_report = """
Claim A (Source 1).
Claim B (Sources 1 and 2).
Claim C (Sources 1, 2).
Claim D (Sources 1 & 2).
Invalid claim (Source 5).
"""

test_sources = [
    {
        "title": "EY India AI Report",
        "url": "https://www.ey.com/",
        "content": "AI could transform 38 million jobs."
    },
    {
        "title": "NITI Aayog Report",
        "url": "https://www.niti.gov.in/",
        "content": "India needs AI skilling initiatives."
    }
]

results = validate_citations(test_report, test_sources)

print("RETURNLOOP AI - MULTIPLE CITATION FORMAT TEST")
print("=" * 55)

for result in results:
    print(
        f"Source {result['source_number']}: "
        f"{result['status']} - {result['message']}"
    )

# Validation checks
assert len(results) == 3

assert results[0]["source_number"] == 1
assert results[0]["status"] == "VALID_REFERENCE"

assert results[1]["source_number"] == 2
assert results[1]["status"] == "VALID_REFERENCE"

assert results[2]["source_number"] == 5
assert results[2]["status"] == "INVALID"

print("\nALL CITATION FORMAT TESTS PASSED!")

