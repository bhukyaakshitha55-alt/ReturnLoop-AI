
from research_planner import plan_research
from research_engine import search_web
from evidence_evaluator import evaluate_evidence

question = """
Analyze the impact of Artificial Intelligence on
employment opportunities in India by 2030.
"""

print("=" * 55)
print("RETURNLOOP AI - EVIDENCE EVALUATOR V2")
print("=" * 55)

# Step 1: Generate research queries
print("\n[1] Planning research...")

queries = plan_research(question)

# Step 2: Collect sources and article content
print("\n[2] Searching and extracting evidence...")

all_sources = []

for query in queries:

    print("\nSearching:", query)

    sources = search_web(query, max_results=2)

    all_sources.extend(sources)

# Step 3: Show extraction statistics
successful = sum(
    1 for source in all_sources
    if source.get("content")
)

snippet_only = len(all_sources) - successful

print("\n[3] SOURCE STATISTICS")
print("=" * 55)

print("Total sources:", len(all_sources))
print("Full content extracted:", successful)
print("Snippet-only sources:", snippet_only)

# Step 4: Evaluate evidence
if all_sources:

    print("\n[4] Evaluating evidence...")

    report = evaluate_evidence(
        question,
        all_sources
    )

    print("\n" + "=" * 55)
    print("UPGRADED EVIDENCE EVALUATION REPORT")
    print("=" * 55)

    print(report)

else:
    print("\nNo sources collected. Evaluation cannot continue.")
