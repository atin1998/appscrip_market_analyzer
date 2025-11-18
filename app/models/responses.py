
from pydantic import BaseModel
from typing import List, Dict

class Opportunity(BaseModel):
    ticker: str
    signal: str
    confidence: float
    reason: str

class AnalysisResponse(BaseModel):
    sector: str
    generated_at: float
    session_id: str
    summary: str
    opportunities: List[Opportunity]
    metadata: Dict