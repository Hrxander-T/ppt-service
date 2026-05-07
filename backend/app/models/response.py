from pydantic import BaseModel
from typing import List, Optional

class ImageData(BaseModel):
    format: str
    data: str

class SlideData(BaseModel):
    slide: int
    texts: List[str]
    images: List[ImageData]

class ExtractResponse(BaseModel):
    slides: List[SlideData]

class SummaryResponse(BaseModel):
    summary: str
    topic: str
    takeaways: List[str]

class Insight(BaseModel):
    type: str
    text: str
    slide: int

class InsightStats(BaseModel):
    total_slides: int
    slides_with_data: int
    dominant_theme: str

class InsightsResponse(BaseModel):
    insights: List[Insight]
    stats: InsightStats
