from pydantic import BaseModel
from typing import List


class AnalyzeRequest(BaseModel):
    content: str


class SecurityIssue(BaseModel):
    title: str
    severity: str
    risk_score: int
    matched_text: str
    explanation: str
    remediation: str

class AnalyzeResponse(BaseModel):
    issues: List[SecurityIssue]
    summary: str
    total_risk_score: int
    normalized_risk_score: float
    risk_level: str