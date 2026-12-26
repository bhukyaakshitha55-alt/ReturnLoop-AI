
from research_planner import plan_research

question = """
Analyze the impact of Artificial Intelligence on
employment opportunities in India by 2030.
"""

print("ReturnLoop AI: Research Planning Started\n")

queries = plan_research(question)

print("Generated Research Queries:\n")

for i, query in enumerate(queries, start=1):
    print(f"{i}. {query}")

print("\nTotal queries generated:", len(queries))
