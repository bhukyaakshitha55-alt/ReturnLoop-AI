
import streamlit as st

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ReturnLoop AI",
    page_icon="🔄",
    layout="wide"
)

# --------------------------------------------------
# 2. TEMPORARY GEMINI SECRETS DIAGNOSTIC
# --------------------------------------------------

import os
from dotenv import load_dotenv

load_dotenv()

try:
    api_key_available = bool(st.secrets["GEMINI_API_KEY"])
except Exception:
    api_key_available = bool(os.getenv("GEMINI_API_KEY"))

try:
    model_available = bool(st.secrets["GEMINI_MODEL"])
except Exception:
    model_available = bool(os.getenv("GEMINI_MODEL"))

st.write("Gemini API key available:", api_key_available)
st.write("Gemini model available:", model_available)
# --------------------------------------------------
# 3. IMPORT PROJECT MODULES
# --------------------------------------------------

from citation_validator import validate_citations

from claim_verifier import (
    extract_claims,
    prepare_claim_evidence,
    verify_claims_with_gemini
)

from research_agent import run_research


# --------------------------------------------------
# 4. APPLICATION HEADER
# --------------------------------------------------

st.title("🔄 ReturnLoop AI")

st.subheader(
    "Adaptive, Evidence-Driven Autonomous Research Agent"
)

st.markdown("""
Research smarter with an AI agent that searches multiple sources,
evaluates evidence, identifies information gaps, and improves
its research iteratively.
""")

st.divider()


# --------------------------------------------------
# 5. RESEARCH INPUT
# --------------------------------------------------

st.header("Start Your Research")

research_question = st.text_area(
    "What would you like ReturnLoop AI to investigate?",
    placeholder=(
        "Example: Analyze the impact of Artificial Intelligence "
        "on employment opportunities in India by 2030."
    ),
    height=130
)


# --------------------------------------------------
# 6. AUTONOMOUS RESEARCH WORKFLOW
# --------------------------------------------------

if st.button(
    "🚀 Start Autonomous Research",
    use_container_width=True
):

    if not research_question.strip():

        st.warning(
            "Please enter a research question first."
        )

    else:

        try:

            with st.spinner(
                "ReturnLoop AI is researching and evaluating evidence..."
            ):

                result = run_research(
                    research_question.strip()
                )

            st.success(
                "Research workflow completed!"
            )

            # ------------------------------------------
            # RESEARCH METRICS
            # ------------------------------------------

            st.header("Research Results")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Unique Sources",
                    len(result["sources"])
                )

            with col2:
                st.metric(
                    "Search Queries",
                    len(result["queries"])
                )

            with col3:
                st.metric(
                    "Duplicates Skipped",
                    result["duplicate_sources_skipped"]
                )

            # ------------------------------------------
            # EVIDENCE EVALUATION
            # ------------------------------------------

            st.subheader(
                "Evidence Evaluation Report"
            )

            st.markdown(
                result["evaluation"]
            )

            # ------------------------------------------
            # CITATION VALIDATION
            # ------------------------------------------

            st.divider()

            st.subheader(
                "Citation Validation Report"
            )

            citation_results = validate_citations(
                result["evaluation"],
                result["sources"]
            )

            if not citation_results:

                st.info(
                    "No source references were detected in the report."
                )

            else:

                valid_count = sum(
                    1 for item in citation_results
                    if item["status"] == "VALID_REFERENCE"
                )

                invalid_count = sum(
                    1 for item in citation_results
                    if item["status"] == "INVALID"
                )

                warning_count = sum(
                    1 for item in citation_results
                    if item["status"] == "WARNING"
                )

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Valid References",
                    valid_count
                )

                col2.metric(
                    "Invalid References",
                    invalid_count
                )

                col3.metric(
                    "Warnings",
                    warning_count
                )

                for citation in citation_results:

                    message = (
                        f"Source {citation['source_number']}: "
                        f"{citation['message']}"
                    )

                    if citation["status"] == "VALID_REFERENCE":

                        st.success(message)

                    elif citation["status"] == "INVALID":

                        st.error(message)

                    else:

                        st.warning(message)

            # ------------------------------------------
            # CLAIM-LEVEL SEMANTIC VERIFICATION
            # ------------------------------------------

            st.divider()

            st.subheader(
                "🔍 Claim-Level Semantic Verification"
            )

            claims = extract_claims(
                result["evaluation"]
            )

            if not claims:

                st.info(
                    "No cited claims were found for semantic verification."
                )

            else:

                with st.spinner(
                    "Gemini is verifying individual research claims..."
                ):

                    claims_with_evidence = prepare_claim_evidence(
                        claims,
                        result["sources"]
                    )

                    verification_results = verify_claims_with_gemini(
                        claims_with_evidence
                    )

                st.success(
                    f"Evaluated {len(verification_results)} claims."
                )

                for index, item in enumerate(
                    verification_results,
                    start=1
                ):

                    verification = item["verification"]

                    verdict = verification["verdict"]

                    with st.expander(
                        f"Claim {index}: {verdict}",
                        expanded=True
                    ):

                        st.write("**Claim:**")
                        st.write(item["claim"])

                        st.write("**Verdict:**")
                        st.write(verdict)

                        st.write("**Explanation:**")
                        st.write(
                            verification["explanation"]
                        )

                        st.write("**Confidence:**")
                        st.write(
                            verification["confidence"]
                        )

                        st.write("**Supporting Sources:**")
                        st.write(
                            verification["supporting_source_numbers"]
                        )

            # ------------------------------------------
            # COLLECTED SOURCES
            # ------------------------------------------

            st.divider()

            st.subheader(
                "Collected Sources"
            )

            for index, source in enumerate(
                result["sources"],
                start=1
            ):

                with st.expander(
                    f"Source {index}: "
                    f"{source.get('title', 'Untitled')}"
                ):

                    st.write(
                        "**URL:**",
                        source.get("url", "Unavailable")
                    )

                    st.write(
                        "**Extraction Status:**",
                        source.get("extraction_status", "Unknown")
                    )

                    content = source.get("content", "")
                    snippet = source.get("snippet", "")

                    if content:

                        st.write(
                            "**Extracted Content:**"
                        )

                        st.write(
                            content[:2000]
                        )

                    else:

                        st.write(
                            "**Search Result Snippet:**"
                        )

                        st.write(
                            snippet or "No content available."
                        )

        except Exception as error:

            st.error(
                "The research workflow encountered an error."
            )

            st.exception(error)
