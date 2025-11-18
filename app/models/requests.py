# app/models/requests.py

from pydantic import BaseModel, Field
from typing import Optional

class AnalyzeRequest(BaseModel):
    sector: str = Field(..., example="technology")
    days: int = Field(30, ge=1, le=365)
    risk_appetite: str = Field("moderate", example="moderate")
    session_id: Optional[str] = None
