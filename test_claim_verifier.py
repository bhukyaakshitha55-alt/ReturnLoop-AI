
from claim_verifier import (
    extract_claims,
    prepare_claim_evidence,
    verify_claims_with_gemini
)


test_report = """
GenAI could transform 38 million jobs by 2030 (Source 1).

India needs AI reskilling initiatives (Source 2).

This statement has no citation.
"""


test_sources = [
    {
        "title": "EY India AI Report",
        "url": "https://www.ey.com/",
        "content": (
            "GenAI could transform 38 million jobs by 2030."
        )
    },
    {
        "title": "NITI Aayog Report",
        "url": "https://www.niti.gov.in/",
        "content": (
            "India needs AI skilling initiatives."
        )
    }
]


claims = extract_claims(test_report)

evidence = prepare_claim_evidence(
    claims,
    test_sources
)

print("RETURNLOOP AI - CLAIM EVIDENCE MAPPING")
print("=" * 55)

for index, item in enumerate(evidence, start=1):

    print(f"\nClaim {index}:")
    print(item["claim"])

    for source in item["evidence_items"]:

        print("Source:", source["source_number"])
        print("Title:", source["title"])
        print("Status:", source["status"])


print("\nStarting Gemini semantic verification...")

verification_results = verify_claims_with_gemini(evidence)

print("\nSEMANTIC VERIFICATION RESULTS")
print("=" * 55)

for index, item in enumerate(verification_results, start=1):

    print(f"\nClaim {index}:")
    print(item["claim"])

    print("Verdict:", item["verification"]["verdict"])
    print("Explanation:", item["verification"]["explanation"])
    print("Confidence:", item["verification"]["confidence"])


assert len(verification_results) == 2

print("\nCLAIM VERIFICATION TEST COMPLETED!")
