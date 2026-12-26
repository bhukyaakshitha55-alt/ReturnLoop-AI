
from ddgs import DDGS
import requests
from urllib.parse import urljoin

from content_extractor import extract_page_content


SEARCH_BACKENDS = ["bing", "yahoo"]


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
        print("[URL RESOLUTION ERROR]:", repr(error))

    return ""


def search_web(query, max_results=5):
    """Search using multiple backends and extract webpage content."""

    sources = []
    results = []

    print(f"\n[SEARCH STARTED] Query: {query}")

    # Try Bing first, then Yahoo.
    for backend in SEARCH_BACKENDS:
        try:
            print(f"[SEARCH BACKEND]: {backend}")

            with DDGS() as ddgs:
                results = list(
                    ddgs.text(
                        query,
                        max_results=max_results,
                        backend=backend
                    )
                )

            if results:
                print(
                    f"[SEARCH SUCCESS]: {backend} returned "
                    f"{len(results)} results"
                )
                break

        except Exception as error:
            print(f"[BACKEND ERROR - {backend}]:", repr(error))

    if not results:
        raise RuntimeError(
            f"All search backends failed for query: {query}"
        )

    for result in results:

        original_url = result.get("href", "")
        resolved_url = resolve_url(original_url)

        if not resolved_url:
            print("[SKIPPED] Could not resolve URL:", original_url)
            continue

        print("[EXTRACTING]:", resolved_url)

        try:
            page = extract_page_content(resolved_url)

            sources.append({
                "title": result.get("title", "Untitled"),
                "url": resolved_url,
                "snippet": result.get("body", ""),
                "content": page.get("content", ""),
                "extraction_status": page.get("status", "Unknown"),
                "query": query
            })

            print(
                "[EXTRACTION STATUS]:",
                page.get("status", "Unknown")
            )

        except Exception as extraction_error:
            print("[EXTRACTION ERROR]:", repr(extraction_error))

    print("[TOTAL SOURCES COLLECTED]:", len(sources))

    return sources

