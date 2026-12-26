
from research_agent import run_research

question = """
Analyze the impact of Artificial Intelligence on
employment opportunities in India by 2030.
"""

results = run_research(
    question,
    max_loops=2
)

print("\nFINAL RESEARCH SUMMARY")
print("=" * 55)

print("Research question:", results["question"])
print("Total queries:", len(results["queries"]))
print("Total sources:", len(results["sources"]))

print("\nCOLLECTED SOURCES:")

for i, source in enumerate(results["sources"], start=1):
    print(f"\n{i}. {source['title']}")
    print("URL:", source["url"])
