
from ddgs import DDGS
import requests
from urllib.parse import urljoin

from content_extractor import extract_page_content


def resolve_url(search_url):
    """Resolve DuckDuckGo redirects into destination URLs."""

    if not search_url:
        return ""

    if search_url.startswith(("https://", "http://")):
        if "duckduckgo.com/go/" not in search_url:
            return search_url

    full_url = urljoin("https://duckduckgo.com", search_url)

    try:
        response = requests.get(
            full_url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=10,
            allow_redirects=True
        )

        final_url = response.url

        if "duckduckgo.com/go/" not in final_url:
            return final_url

    except requests.RequestException:
        pass

    return ""


def search_web(query, max_results=5):
    """Search the web and extract actual webpage content."""

    sources = []

    try:
        with DDGS() as ddgs:
            results = list(
    ddgs.text(
        query,
        max_results=max_results,
        backend="google"
    )
)

        for result in results:

            original_url = result.get("href", "")
            resolved_url = resolve_url(original_url)

            if not resolved_url:
                continue

            print("Extracting:", resolved_url)

            page = extract_page_content(resolved_url)

            sources.append({
                "title": result.get("title", "Untitled"),
                "url": resolved_url,
                "snippet": result.get("body", ""),
                "content": page["content"],
                "extraction_status": page["status"],
                "query": query
            })

    except Exception as error:
        print("Search error:", error)

    return sources

