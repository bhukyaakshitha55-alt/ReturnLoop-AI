
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")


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

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    queries = [
        line.strip()
        for line in response.text.splitlines()
        if line.strip()
    ]

    return queries[:4]
