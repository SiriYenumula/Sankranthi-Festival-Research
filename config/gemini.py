
from langchain_google_genai import ChatGoogleGenerativeAI
from config.settings import GOOGLE_API_KEY


def get_gemini_model():
    """Initialize and return the Gemini model."""

    return ChatGoogleGenerativeAI(
        model="gemini-3.8-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0.2
    )


if __name__ == "__main__":
    try:
        llm = get_gemini_model()

        response = llm.invoke(
            "Introduce yourself in one sentence."
        )

        print("Gemini connection successful!")
        print("Response:", response.content)

    except Exception as error:
        print("Gemini connection failed.")
        print("Error:", error)
