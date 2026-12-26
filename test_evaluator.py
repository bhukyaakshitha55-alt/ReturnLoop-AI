
from research_planner import plan_research
from research_engine import search_web
from evidence_evaluator import evaluate_evidence

question = """
Analyze the impact of Artificial Intelligence on
employment opportunities in India by 2030.
"""

print("=" * 55)
print("RETURNLOOP AI - EVIDENCE EVALUATION TEST")
print("=" * 55)

# Step 1: Generate research queries
print("\n[1] Planning research...")

queries = plan_research(question)

# Step 2: Collect evidence
print("\n[2] Collecting research evidence...")

all_sources = []

for query in queries:
    print("Searching:", query)

    sources = search_web(query, max_results=3)
    all_sources.extend(sources)

print("\nTotal sources collected:", len(all_sources))

# Step 3: Evaluate evidence
print("\n[3] Gemini is evaluating the evidence...")

if all_sources:
    report = evaluate_evidence(question, all_sources)

    print("\n" + "=" * 55)
    print("EVIDENCE EVALUATION REPORT")
    print("=" * 55)

    print(report)

else:
    print("No evidence collected. Evaluation cannot continue.")
