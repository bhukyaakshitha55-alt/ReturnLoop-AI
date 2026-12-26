
from content_extractor import extract_page_content

url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"

print("Testing ReturnLoop AI PDF Extraction...")
print("=" * 55)

result = extract_page_content(url)

print("Extraction status:", result["status"])
print("Extracted characters:", len(result["content"]))

print("\nPDF TEXT PREVIEW:")
print(result["content"][:1000])
