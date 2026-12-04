from src.schemas import FestivalReport
from config.gemini import get_gemini_model
from src.prompts import RESEARCH_PROMPT


def conduct_research():
    """Research Sankranthi business regions and trends using Gemini."""

    try:
        llm = get_gemini_model()

        structured_llm = llm.with_structured_output(FestivalReport)
        response = structured_llm.invoke(RESEARCH_PROMPT)

        return response.model_dump()
        

    except Exception as error:
        print(f"Research failed: {error}")
        return None