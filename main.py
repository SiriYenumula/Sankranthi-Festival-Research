
import json

from src.research import conduct_research
from src.sentiment import analyze_sentiment
from src.consolidation import consolidate_results
from src.source_verification import verify_source


def main():
    print("Starting Sankranthi Festival Research...")

    # Step 1: Conduct research
    research_data = conduct_research()

    if not research_data:
        print("Research could not be completed.")
        return

    # Step 2: Verify research sources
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

    print("\nSource verification completed!")

    # Step 3: Analyze sentiment
    sentiment_data = analyze_sentiment(research_data)

    if not sentiment_data:
        print("Sentiment analysis could not be completed.")
        return

    # Step 4: Consolidate results
    final_report = consolidate_results(
        research_data,
        sentiment_data
    )

    # Add source verification results
    final_report["source_verification"] = verification_results

    # Step 5: Save final report as JSON
    with open(
        "outputs/sankranthi_report.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            final_report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nJSON report saved successfully!")
    print("\nResearch completed successfully!")


if __name__ == "__main__":
    main()
