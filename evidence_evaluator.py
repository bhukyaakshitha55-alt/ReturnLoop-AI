
import os
import time
from urllib.parse import urlparse

import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

# Load Gemini credentials from Streamlit Cloud Secrets
# or fall back to the local .env file.

try:
    api_key = st.secrets["GEMINI_API_KEY"]
    MODEL = st.secrets["GEMINI_MODEL"]

except Exception:
    api_key = os.getenv("GEMINI_API_KEY")
    MODEL = os.getenv("GEMINI_MODEL")


if not api_key:
    raise ValueError("GEMINI_API_KEY is not configured.")

if not MODEL:
    raise ValueError("GEMINI_MODEL is not configured.")

client = genai.Client(api_key=api_key)


def evaluate_evidence(question, sources):

    evidence_text = ""

    for i, source in enumerate(sources, start=1):

        content = source.get("content", "")
        extraction_status = source.get(
            "extraction_status",
            "not_available"
        )

        url = source.get("url", "")
        host = urlparse(url).netloc if url else "Unknown"

        if content:
            evidence = content
            evidence_type = "EXTRACTED CONTENT"
        else:
            evidence = source.get("snippet", "")
            evidence_type = "SEARCH SNIPPET ONLY"

        evidence_text += f"""
SOURCE NUMBER: {i}
EXACT SOURCE TITLE: {source.get('title', 'Unknown')}
EXACT SOURCE URL: {url}
HOSTING DOMAIN: {host}
EVIDENCE TYPE: {evidence_type}
EXTRACTION STATUS: {extraction_status}

AVAILABLE EVIDENCE:
{evidence[:5000]}

----------------------------------------
"""

    prompt = f"""
You are the Evidence Evaluation Agent of ReturnLoop AI.

RESEARCH QUESTION:
{question}

COLLECTED SOURCE RECORDS:
{evidence_text}

CRITICAL SOURCE ATTRIBUTION RULES:

1. The source numbers, titles, URLs and hosting domains
   above are authoritative input records.

2. Never change, invent, renumber or interchange source numbers.

3. Always identify a source using its exact source number.

4. Do not confuse the document publisher with the
   website hosting the document.

5. For example, a NASSCOM document hosted on Scribd
   must not automatically be described as a Scribd report.
   Distinguish the document title, publisher (if established),
   and hosting platform.

6. Never infer a publisher solely from a domain or title.

7. If publisher identity cannot be established from evidence,
   explicitly state that it is unverified.

8. Do not describe a source as successfully extracted
   unless its extraction metadata supports that description.

9. Do not treat an error message extracted from a webpage
   as substantive research evidence.

10. Never invent statistics, facts, source details,
    contradictions or citations.

11. Distinguish extracted content from search snippets.

12. Treat forecasts and projections as estimates,
    not guaranteed future outcomes.

13. Identify insufficient evidence explicitly.

14. Every source reference in the report must correspond
    to the exact source number supplied above.

RESEARCH ANALYSIS:

Evaluate the evidence against the research question.

Identify:
- Topics supported by the collected evidence.
- Important information gaps.
- Genuine contradictions, if any.
- Evidence quality and extraction limitations.
- Statistics and claims requiring further verification.

When discussing source reliability, explain the basis
for the assessment. Do not assume authority from a title.

Provide these sections:

1. COVERED TOPICS
2. IMPORTANT INFORMATION GAPS
3. POSSIBLE CONTRADICTIONS
4. EVIDENCE QUALITY
5. UNVERIFIED STATISTICS AND CLAIMS
6. ADDITIONAL SEARCH QUERIES

Suggest exactly three distinct additional search queries.

Return a clearly structured report.
"""

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            return response.text

        except Exception as error:

            print(
                f"Gemini request failed "
                f"(attempt {attempt + 1}/3): {error}"
            )

            if attempt < 2:
                time.sleep(5)

    raise RuntimeError(
        "Gemini was unavailable after 3 attempts. "
        "Please try again later."
    )
