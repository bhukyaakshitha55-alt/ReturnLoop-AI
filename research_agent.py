
import os
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

import streamlit as st
from dotenv import load_dotenv
from google import genai

from research_planner import plan_research
from research_engine import search_web
from evidence_evaluator import evaluate_evidence


load_dotenv()


def get_gemini_client():
    """Load Gemini credentials from Streamlit Secrets or local .env."""

    try:
        api_key = st.secrets["GEMINI_API_KEY"]
        model = st.secrets["GEMINI_MODEL"]
    except Exception:
        api_key = os.getenv("GEMINI_API_KEY")
        model = os.getenv("GEMINI_MODEL")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured.")

    if not model:
        raise ValueError("GEMINI_MODEL is not configured.")

    return genai.Client(api_key=api_key), model


def normalize_url(url):
    """Normalize URLs to identify duplicate webpages."""

    if not url:
        return ""

    try:
        parts = urlsplit(url.strip())

        tracking_parameters = {
            "utm_source",
            "utm_medium",
            "utm_campaign",
            "utm_term",
            "utm_content",
            "fbclid",
            "gclid"
        }

        query_parameters = [
            (key, value)
            for key, value in parse_qsl(parts.query)
            if key.lower() not in tracking_parameters
        ]

        normalized = urlunsplit((
            parts.scheme.lower(),
            parts.netloc.lower(),
            parts.path.rstrip("/") or "/",
            urlencode(query_parameters),
            ""
        ))

        return normalized

    except Exception:
        return url.strip()


def add_unique_sources(new_sources, all_sources, seen_urls):
    """Add only sources with URLs not already collected."""

    added = 0
    duplicates = 0

    for source in new_sources:

        url = source.get("url", "")
        normalized_url = normalize_url(url)

        if not normalized_url:
            duplicates += 1
            continue

        if normalized_url in seen_urls:
            duplicates += 1
            continue

        seen_urls.add(normalized_url)
        all_sources.append(source)
        added += 1

    return added, duplicates


def run_research(question, max_loops=2):

    all_sources = []
    searched_queries = set()
    seen_urls = set()

    total_duplicates = 0

    print("\n" + "=" * 55)
    print("RETURNLOOP AI - AUTONOMOUS RESEARCH AGENT")
    print("=" * 55)

    # Initial research planning
    print("\n[1] PLANNING INITIAL RESEARCH...")

    queries = plan_research(question)

    # Initial search
    for query in queries:

        normalized_query = query.strip().lower()

        if not normalized_query:
            continue

        if normalized_query in searched_queries:
            continue

        searched_queries.add(normalized_query)

        print("\nSearching:", query)

        sources = search_web(query, max_results=3)

        added, duplicates = add_unique_sources(
            sources,
            all_sources,
            seen_urls
        )

        total_duplicates += duplicates

        print("New sources:", added)
        print("Duplicates skipped:", duplicates)

    # Iterative evidence evaluation
    final_evaluation = ""

    for loop in range(1, max_loops + 1):

        print("\n" + "=" * 55)
        print(f"RETURN SEARCH LOOP {loop}/{max_loops}")
        print("=" * 55)

        if not all_sources:
            print("No evidence available for evaluation.")
            break

        print("\n[2] EVALUATING COLLECTED EVIDENCE...")

        final_evaluation = evaluate_evidence(
            question,
            all_sources
        )

        print("\nEVALUATION REPORT:")
        print(final_evaluation)

        # Stop after final permitted evaluation
        if loop == max_loops:
            print("\nMaximum research loops reached.")
            break

        print("\n[3] EXTRACTING ADDITIONAL SEARCH QUERIES...")

        followup_queries = plan_followup_queries(
            question,
            final_evaluation
        )

        new_queries = []

        for query in followup_queries:

            normalized_query = query.strip().lower()

            if not normalized_query:
                continue

            if normalized_query not in searched_queries:
                new_queries.append(query)

        if not new_queries:
            print("No new search queries generated.")
            break

        print("\n[4] SEARCHING FOR MISSING EVIDENCE...")

        for query in new_queries:

            normalized_query = query.strip().lower()

            searched_queries.add(normalized_query)

            print("\nReturn search:", query)

            sources = search_web(query, max_results=3)

            added, duplicates = add_unique_sources(
                sources,
                all_sources,
                seen_urls
            )

            total_duplicates += duplicates

            print("New sources:", added)
            print("Duplicates skipped:", duplicates)

    print("\n" + "=" * 55)
    print("RESEARCH WORKFLOW FINISHED")
    print("=" * 55)

    print("Unique queries:", len(searched_queries))
    print("Unique sources:", len(all_sources))
    print("Duplicate sources skipped:", total_duplicates)

    return {
        "question": question,
        "sources": all_sources,
        "queries": list(searched_queries),
        "evaluation": final_evaluation,
        "duplicate_sources_skipped": total_duplicates
    }


def plan_followup_queries(question, evaluation):

    client, model = get_gemini_client()

    prompt = f"""
You are the adaptive research planner of ReturnLoop AI.

Original research question:
{question}

Evidence evaluation:
{evaluation}

Generate exactly three NEW and specific web search queries.

Focus on:
- Missing information
- Unanswered research questions
- Weak evidence coverage

Avoid repeating previous queries.

Return only the three queries, one per line.
Do not include numbering or explanations.
"""

    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    if not response.text:
        return []

    queries = [
        line.strip().lstrip("0123456789.-) ")
        for line in response.text.splitlines()
        if line.strip()
    ]

    return queries[:3]
