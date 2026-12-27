# 🔄 ReturnLoop AI

## The Adaptive, Evidence-Driven Autonomous Research Agent

**Research. Discover. Verify. Improve. Repeat.**

ReturnLoop AI is an AI-powered autonomous research agent designed to make web research more systematic and evidence-driven.

It searches multiple sources, extracts available information, evaluates evidence quality, identifies research gaps, and performs additional searches to improve its findings.

Unlike a basic search interface, ReturnLoop AI follows an iterative research workflow: it plans, searches, evaluates, identifies gaps, and searches again.

---

## Problem Statement

Traditional web research often requires users to manually:

- Search across multiple websites.
- Read and compare different sources.
- Identify reliable evidence.
- Find missing information.
- Check whether claims have supporting references.

This process can be time-consuming and difficult to organize.

## Our Solution

ReturnLoop AI automates key stages of the research process through an adaptive, multi-step AI agent.

The system:

1. Understands the user's research question.
2. Generates targeted search queries.
3. Collects information from multiple web sources.
4. Extracts available webpage and PDF text.
5. Evaluates evidence quality and research coverage.
6. Identifies information gaps and potential contradictions.
7. Generates follow-up queries.
8. Performs additional research.
9. Validates source references and checks claim-evidence relationships.

## Key Features

- **Intelligent Research Planning:** Generates targeted search queries based on the research question.
- **Multi-Source Web Search:** Collects information from multiple online sources using Tavily.
- **Content Extraction:** Extracts readable content from supported webpages and text-based PDFs.
- **Evidence Evaluation:** Evaluates evidence quality, coverage, and limitations.
- **Adaptive Research Loop:** Identifies gaps and generates follow-up searches.
- **URL Deduplication:** Avoids repeatedly adding the same source.
- **Citation Validation:** Checks source references and content availability.
- **Claim-Evidence Verification:** Uses AI-based verification to assess whether collected evidence supports individual claims.
- **Interactive Interface:** Provides a Streamlit interface for submitting research questions and viewing results.

## How It Works

```text
          USER RESEARCH QUESTION
                    |
                    v
          RESEARCH PLANNER
                    |
                    v
          SEARCH QUERY GENERATION
                    |
                    v
               TAVILY SEARCH
                    |
                    v
          CONTENT EXTRACTION
                    |
                    v
          SOURCE DEDUPLICATION
                    |
                    v
          EVIDENCE EVALUATION
                    |
                    v
          IDENTIFY RESEARCH GAPS
                    |
                    v
          GENERATE FOLLOW-UP QUERIES
                    |
                    v
             ITERATIVE SEARCH
                    |
                    v
          CLAIM & CITATION CHECKS
                    |
                    v
              FINAL REPORT
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Streamlit | Interactive web application |
| Google Gemini API | AI-powered planning, evaluation and verification |
| Tavily API | Multi-source web search |
| Requests | HTTP requests |
| Trafilatura | Webpage content extraction |
| PyMuPDF | PDF text extraction |
| BeautifulSoup | HTML processing |
| python-dotenv | Environment variable management |

## Project Structure

```text
ReturnLoop-AI/
│
├── app.py
├── research_planner.py
├── research_engine.py
├── research_agent.py
├── content_extractor.py
├── evidence_evaluator.py
├── citation_validator.py
├── claim_verifier.py
│
├── requirements.txt
├── .gitignore
├── README.md
│
└── test_*.py
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/bhukyaakshitha55-alt/ReturnLoop-AI.git
cd ReturnLoop-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
TAVILY_API_KEY=your_tavily_api_key
```

Replace the placeholders with your own API credentials.

**Important:** Never publish your API keys or commit your `.env` file to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Example Research Question

```text
How will artificial intelligence impact employment
opportunities in India by 2030?
```

ReturnLoop AI plans the research, searches for relevant sources, evaluates collected evidence, identifies gaps, and conducts follow-up searches.

## Testing

The project includes individual test scripts for major components, including:

- Research planning
- Search and content extraction
- Research workflow
- URL deduplication
- Citation validation
- Claim verification
- PDF extraction
- Evidence evaluation

Run an individual test using:

```bash
python test_claim_verifier.py
```

Replace the filename with the test you want to execute.

## Limitations

- Some websites restrict automated access, so complete webpage extraction is not always possible.
- Image-only PDFs are not processed using OCR.
- AI-generated evaluations and claim-verification results can contain errors.
- Citation validation checks reference availability; it does not independently establish factual correctness.
- Claim verification assesses whether available evidence supports a claim; it does not independently prove that the claim is true.
- Search results and AI model availability may vary.
- Human review is recommended before relying on research findings for important decisions.

## Future Scope

- Integration with additional trusted research databases.
- Stronger source credibility assessment.
- Improved semantic claim verification.
- Better contradiction detection.
- Research history and report export.
- More robust handling of inaccessible documents.
- Scalability and performance improvements.

## Hackathon Project

**Project:** ReturnLoop AI  
**Category:** AI Agents  
**Core Concept:** Adaptive, evidence-driven autonomous research.

**GitHub Repository:**  
https://github.com/bhukyaakshitha55-alt/ReturnLoop-AI

**Live Application:**  
https://returnloop-ai-ztrbpxqqdgubv9acg7pzft.streamlit.app/

---

*ReturnLoop AI — Making research iterative, intelligent, and evidence-driven.*