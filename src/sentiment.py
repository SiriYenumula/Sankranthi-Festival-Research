from config.gemini import get_gemini_model


def analyze_sentiment(research_data):
    """Analyze cultural, business and harvesting sentiment."""

    prompt = f"""
    Analyze the following Sankranthi festival research:

    {research_data}

    Identify:
    1. Cultural sentiment
    2. Business sentiment
    3. Harvesting and agricultural sentiment

    For each category, provide:
    - Overall sentiment: Positive, Negative, Neutral or Mixed
    - Supporting evidence
    - Key observations
    - Confidence level

    Do not invent information.
    """

    try:
        llm = get_gemini_model()
        response = llm.invoke(prompt)
        return response.content

    except Exception as error:
        print(f"Sentiment analysis failed: {error}")
        return None