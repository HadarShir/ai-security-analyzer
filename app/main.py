from fastapi import FastAPI
from app.models import AnalyzeRequest, AnalyzeResponse, SecurityIssue
from app.analyzer import detect_issues
from app.llm_explainer import explain_issue
from app.rules import RULES

app = FastAPI(title="AI Security Misconfiguration Analyzer")


@app.get("/")
def root():
    return {
        "service": "AI Security Analyzer",
        "status": "running"
    }


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest):
    raw_issues = detect_issues(request.content)
    issues = []

    for raw_issue in raw_issues:
        explanation_data = explain_issue(raw_issue)

        issues.append(
            SecurityIssue(
                title=raw_issue["title"],
                severity=raw_issue["severity"],
                risk_score=raw_issue["risk_score"],
                matched_text=raw_issue["matched_text"],
                explanation=explanation_data["explanation"],
                remediation=explanation_data["remediation"]
            )
        )

    summary = f"Detected {len(issues)} potential security issue(s)."
    total_risk_score = sum(issue.risk_score for issue in issues)

    max_possible_score = sum(rule["risk_score"] for rule in RULES)
    normalized_risk_score = (
        (total_risk_score / max_possible_score) * 100
        if max_possible_score > 0 else 0
    )

    if normalized_risk_score < 20:
        risk_level = "Low"
    elif normalized_risk_score < 50:
        risk_level = "Medium"
    elif normalized_risk_score < 80:
        risk_level = "High"
    else:
        risk_level = "Critical"

    return AnalyzeResponse(
        issues=issues,
        summary=summary,
        total_risk_score=total_risk_score,
        normalized_risk_score=normalized_risk_score,
        risk_level=risk_level
    )