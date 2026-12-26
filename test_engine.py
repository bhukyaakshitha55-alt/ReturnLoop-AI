
from research_engine import search_web

query = "AI employment trends in India 2030"

print("=" * 55)
print("RETURNLOOP AI - SEARCH + EXTRACTION TEST")
print("=" * 55)

sources = search_web(query, max_results=3)

print("\nTotal sources retrieved:", len(sources))

for i, source in enumerate(sources, start=1):

    print(f"\n--- SOURCE {i} ---")
    print("Title:", source["title"])
    print("URL:", source["url"])
    print("Extraction status:", source["extraction_status"])

    print(
        "Extracted characters:",
        len(source["content"])
    )

    if source["content"]:
        print("\nArticle preview:")
        print(source["content"][:500])

    else:
        print("\nUsing search snippet:")
        print(source["snippet"])

