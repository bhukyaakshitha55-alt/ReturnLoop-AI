
from evidence_evaluator import evaluate_evidence

question = "How is AI affecting employment opportunities in India?"

test_sources = [
    {
        "title": "Deloitte India AI Skills Report",
        "url": "https://www.deloitte.com/in/en/",
        "content": """
        Deloitte reports that Indian AI talent demand
        is projected to grow from 600,000-650,000
        to more than 1,250,000 during 2022-2027.
        """,
        "snippet": "",
        "extraction_status": "success"
    },
    {
        "title": "Example search result",
        "url": "https://example.com/",
        "content": "",
        "snippet": "AI adoption may affect employment.",
        "extraction_status": "download_failed"
    }
]

print("Testing ReturnLoop AI Evidence Evaluator...\n")

report = evaluate_evidence(question, test_sources)

print("\nEVALUATION REPORT")
print("=" * 55)
print(report)
