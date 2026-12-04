
import json
from src.source_verification import verify_source

# Step 1: Load the existing report
report_path = "outputs/sankranthi_report.json"

with open(report_path, "r", encoding="utf-8") as file:
    report = json.load(file)

research_data = report["research_findings"]

# Step 2: Verify the source URLs
verification_results = []

for region in research_data["regions"]:
    for url in region["source_urls"]:
        result = verify_source(
            url,
            ["Sankranti", "Sankranthi", "Pongal"],
            [region["state"], region["region"]],
            [
                "business",
                "retail",
                "agriculture",
                "harvesting",
                "customs",
                "traditions",
                "celebrations"
            ]
        )
        verification_results.append(result)

# Step 3: Add verification results
report["source_verification"] = verification_results

# Step 4: Save the updated report
with open(report_path, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4, ensure_ascii=False)

print("Source verification completed!")
print("Updated JSON report saved successfully!")
print("Total URLs checked:", len(verification_results))
# Step 5: Clean sentiment analysis metadata
sentiment = report["sentiment_analysis"]

if isinstance(sentiment, list):
    report["sentiment_analysis"] = "\n".join(
        item["text"]
        for item in sentiment
        if isinstance(item, dict) and "text" in item
    )

# Save the cleaned report
with open(report_path, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4, ensure_ascii=False)

print("Sentiment analysis cleaned successfully!")