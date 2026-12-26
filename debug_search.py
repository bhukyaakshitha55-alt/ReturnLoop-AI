from ddgs import DDGS

query = "AI employment trends India 2030"

with DDGS() as ddgs:
    results = list(ddgs.text(query, max_results=3))

for i, result in enumerate(results, start=1):
    print(f"\n--- RESULT {i} ---")
    print(result)