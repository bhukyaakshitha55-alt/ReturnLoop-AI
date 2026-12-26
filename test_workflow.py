
from research_planner import plan_research
from research_engine import search_web

question = """
Analyze the impact of Artificial Intelligence on
employment opportunities in India by 2030.
"""

print("=" * 55)
print("RETURNLOOP AI - AUTONOMOUS RESEARCH WORKFLOW")
print("=" * 55)

# Step 1: AI planning
print("\n[1] Gemini is planning the research...\n")

queries = plan_research(question)

# Step 2: Execute searches
all_sources = []

for i, query in enumerate(queries, start=1):
    print(f"[2] Searching ({i}/{len(queries)}): {query}")

    sources = search_web(query, max_results=3)
    all_sources.extend(sources)

# Step 3: Display evidence
print("\n[3] RESEARCH EVIDENCE COLLECTED")
print("=" * 55)

print("Search queries:", len(queries))
print("Total sources:", len(all_sources))

for i, source in enumerate(all_sources, start=1):
    print(f"\nSOURCE {i}: {source['title']}")
    print("URL:", source['url'])
    print("Evidence:", source['snippet'])

print("\nWorkflow completed!")
