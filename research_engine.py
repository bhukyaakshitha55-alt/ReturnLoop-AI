
import os
import streamlit as st
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()


def get_tavily_api_key():
    """Load Tavily API key from Streamlit Cloud or local .env."""

    try:
        api_key = st.secrets.get("TAVILY_API_KEY", "")
    except Exception:
        api_key = ""

    return api_key or os.getenv("TAVILY_API_KEY")


def search_web(query, max_results=5):
    """Search the web using Tavily and collect research sources."""

    api_key = get_tavily_api_key()

    if not api_key:
        raise ValueError(
            "TAVILY_API_KEY is missing. Configure it in .env "
            "or Streamlit Cloud Secrets."
        )

    client = TavilyClient(api_key=api_key)

    print(f"\n[SEARCH STARTED] Query: {query}")

    try:
        response = client.search(
            query=query,
            search_depth="basic",
            max_results=max_results,
            include_answer=False,
            include_raw_content=False
        )
    except Exception as error:
        raise RuntimeError(
            f"Tavily search failed: {type(error).__name__}: {error}"
        ) from error

    results = response.get("results", [])
    sources = []

    for result in results:
        title = result.get("title", "Untitled")
        url = result.get("url", "")
        snippet = result.get("content", "")

        if not url:
            continue

        sources.append({
            "title": title,
            "url": url,
            "snippet": snippet,
            "content": snippet,
            "extraction_status": "Tavily Search Content",
            "query": query
        })

        print("[SOURCE FOUND]:", title)

    print("[TOTAL SOURCES COLLECTED]:", len(sources))

    return sources
