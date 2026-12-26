
from research_agent import normalize_url, add_unique_sources

all_sources = []
seen_urls = set()

test_sources = [
    {
        "title": "Article A",
        "url": "https://example.com/article?utm_source=google"
    },
    {
        "title": "Article A Duplicate",
        "url": "https://example.com/article#section1"
    },
    {
        "title": "Article B",
        "url": "https://example.com/report"
    }
]

added, duplicates = add_unique_sources(
    test_sources,
    all_sources,
    seen_urls
)

print("RETURNLOOP AI - URL DEDUPLICATION TEST")
print("=" * 45)
print("Sources submitted:", len(test_sources))
print("Unique sources added:", added)
print("Duplicates skipped:", duplicates)
print("Final source count:", len(all_sources))

assert added == 2
assert duplicates == 1
assert len(all_sources) == 2

print("\nTEST PASSED!")
