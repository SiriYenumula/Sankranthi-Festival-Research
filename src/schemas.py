from pydantic import BaseModel, Field
from typing import List, Literal


class RegionFinding(BaseModel):
    state: str
    region: str
    business_sectors: List[str]
    cultural_sentiment: Literal["Positive", "Negative", "Neutral", "Mixed"]
    business_sentiment: Literal["Positive", "Negative", "Neutral", "Mixed"]
    harvesting_sentiment: Literal["Positive", "Negative", "Neutral", "Mixed"]
    evidence: List[str]
    source_urls: List[str]
    publication_dates: List[str]
    confidence: Literal["High", "Medium", "Low"]


class FestivalReport(BaseModel):
    festival: str = "Sankranthi/Pongal"
    year: int = 2027
    states: List[str]
    regions: List[RegionFinding]
    limitations: List[str] = Field(default_factory=list)