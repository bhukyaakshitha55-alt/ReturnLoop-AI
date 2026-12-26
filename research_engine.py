

from ddgs import DDGS
import requests
from urllib.parse import urljoin

from content_extractor import extract_page_content


def resolve_url(search_url):
    """Resolve search URLs into destination URLs."""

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

    except requests.RequestException as error:
        print("URL resolution error:", error)

    return ""


def search_web(query, max_results=5):
    """Search the web and extract actual webpage content."""

    sources = []

    print(f"\n[SEARCH STARTED] Query: {query}")

    try:
        with DDGS() as ddgs:

            results = list(
                ddgs.text(
                    query,
                    max_results=max_results,
                    backend="google"
                )
            )

        print("[SEARCH RESULTS RECEIVED]:", len(results))

        for result in results:

            original_url = result.get("href", "")

            print("[ORIGINAL URL]:", original_url)

            resolved_url = resolve_url(original_url)

            if not resolved_url:
                print("[SKIPPED] Could not resolve URL")
                continue

            print("[EXTRACTING]:", resolved_url)

            try:
                page = extract_page_content(resolved_url)

                print(
                    "[EXTRACTION STATUS]:",
                    page.get("status", "Unknown")
                )

                sources.append({
                    "title": result.get("title", "Untitled"),
                    "url": resolved_url,
                    "snippet": result.get("body", ""),
                    "content": page.get("content", ""),
                    "extraction_status": page.get("status", "Unknown"),
                    "query": query
                })

            except Exception as extraction_error:

                print(
                    "[EXTRACTION ERROR]:",
                    extraction_error
                )

    except Exception as error:

        print("[SEARCH ERROR]:", repr(error))

    print("[TOTAL SOURCES COLLECTED]:", len(sources))

    return sources
