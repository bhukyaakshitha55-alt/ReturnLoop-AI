
import os
import time
import hashlib

from dotenv import load_dotenv
from google import genai

load_dotenv()

import streamlit as st


# Load API credentials from Streamlit Cloud Secrets
# or local .env file.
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


# Initialize Gemini client
client = genai.Client(api_key=api_key)


# Temporary diagnostic: prints fingerprint only, never the API key.
print(
    "[GEMINI KEY FINGERPRINT]:",
    hashlib.sha256(api_key.encode()).hexdigest()[:12]
)


def plan_research(question):

    prompt = f"""
You are the research planning agent of ReturnLoop AI.

Analyze the user's research question and create
4 distinct web search queries.

Requirements:
1. Cover different aspects of the question.
2. Prefer reliable and authoritative sources.
3. Avoid duplicate queries.
4. Make queries specific and useful.

Research question:
{question}

Return ONLY four search queries.
Put each query on a separate line.
Do not include numbering or explanations.
"""

    models_to_try = list(dict.fromkeys([
        MODEL,
        "gemini-3.5-flash-lite",
        "gemini-3.1-flash-lite"
    ]))

    response = None

    for model_name in models_to_try:

        print(f"[GEMINI MODEL]: Trying {model_name}")

        for attempt in range(2):

            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt
                )

                print(f"[GEMINI SUCCESS]: {model_name}")
                break

            except Exception as error:

                status_code = (
                    getattr(error, "code", None)
                    or getattr(error, "status_code", None)
                )

                print(
                    f"[GEMINI ERROR]: Model={model_name}, "
                    f"Status={status_code}, Error={error}"
                )

                if status_code not in (429, 500, 502, 503, 504):
                    raise

                if attempt == 0:
                    time.sleep(2)

        if response is not None:
            break

    if response is None:
        raise RuntimeError(
            "All Gemini models are temporarily unavailable. "
            "Please try again shortly."
        )

    if not response.text:
        raise RuntimeError("Gemini returned an empty research plan.")

    queries = [
        line.strip()
        for line in response.text.splitlines()
        if line.strip()
    ]

    if not queries:
        raise RuntimeError("No search queries were generated.")

    return queries[:4]
