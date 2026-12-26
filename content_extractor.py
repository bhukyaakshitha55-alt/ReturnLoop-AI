
import requests
import trafilatura
import pymupdf


def extract_page_content(url):
    """
    Download a webpage or PDF and extract readable text.
    """

    try:
        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (compatible; ReturnLoopAI/1.0)"
            },
            timeout=20
        )

        response.raise_for_status()

        content_type = response.headers.get(
            "Content-Type", ""
        ).lower()

        # Detect PDF using content type or file signature
        is_pdf = (
            "application/pdf" in content_type
            or response.content.startswith(b"%PDF")
            or url.lower().split("?")[0].endswith(".pdf")
        )

        # PDF extraction
        if is_pdf:

            try:
                document = pymupdf.open(
                    stream=response.content,
                    filetype="pdf"
                )

                extracted_text = "\n".join(
                    page.get_text()
                    for page in document
                )

                document.close()

                if not extracted_text.strip():
                    return {
                        "url": url,
                        "content": "",
                        "status": "pdf_text_extraction_failed"
                    }

                return {
                    "url": url,
                    "content": extracted_text[:12000],
                    "status": "success_pdf"
                }

            except Exception as error:
                return {
                    "url": url,
                    "content": "",
                    "status": f"pdf_extraction_error: {str(error)[:200]}"
                }

        # HTML extraction
        if "text/html" not in content_type:
            return {
                "url": url,
                "content": "",
                "status": "unsupported_content_type"
            }

        extracted_text = trafilatura.extract(
            response.text,
            include_comments=False,
            include_tables=True,
            favor_precision=True
        )

        if not extracted_text:
            return {
                "url": url,
                "content": "",
                "status": "extraction_failed"
            }

        return {
            "url": url,
            "content": extracted_text[:12000],
            "status": "success"
        }

    except requests.RequestException as error:

        return {
            "url": url,
            "content": "",
            "status": f"download_failed: {str(error)[:200]}"
        }

    except Exception as error:

        return {
            "url": url,
            "content": "",
            "status": f"extraction_error: {str(error)[:200]}"
        }

