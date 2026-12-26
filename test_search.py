
from ddgs import DDGS
import requests
from urllib.parse import urljoin

def resolve_url(search_url):
    try:
        full_url = urljoin("https://duckduckgo.com", search_url)

        response = requests.get(
            full_url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=15,
            allow_redirects=True
        )

        if response.status_code == 200:
            return response.url

        return full_url

    except requests.RequestException:
        return urljoin("https://duckduckgo.com", search_url)


query = "Artificial Intelligence employment trends India 2026"

with DDGS() as ddgs:
    results = list(ddgs.text(query, max_results=5))

for i, result in enumerate(results, start=1):
    original_url = result.get("href", "")
    final_url = resolve_url(original_url)

    print(f"\nSource {i}")
    print("Title:", result.get("title"))
    print("Original URL:", original_url)
    print("Resolved URL:", final_url)
    print("Snippet:", result.get("body"))
