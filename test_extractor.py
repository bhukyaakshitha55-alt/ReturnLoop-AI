
from content_extractor import extract_page_content

url = "https://www.deloitte.com/in/en/about/press-room/bridging-the-ai-talent-gap-to-boost-indias-tech-and-economic-impact-deloitte-nasscom-report.html"

print("=" * 55)
print("RETURNLOOP AI - WEBPAGE EXTRACTION TEST")
print("=" * 55)

result = extract_page_content(url)

print("\nExtraction status:", result["status"])
print("URL:", result["url"])

if result["content"]:

    print("\nEXTRACTED ARTICLE CONTENT:")
    print("=" * 55)

    print(result["content"][:3000])

    print("\nTotal extracted characters:",
          len(result["content"]))

else:
    print("\nNo article content extracted.")
    print("Status:", result["status"])
