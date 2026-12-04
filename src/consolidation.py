def consolidate_results(research_data, sentiment_data):
    """Combine research and sentiment analysis."""

    final_report = {
        "project": "Sankranthi Festival Business Sentiment Analysis",
        "festival": "Sankranthi/Pongal 2027",
        "research_findings": research_data,
        "sentiment_analysis": sentiment_data
    }

    return final_report