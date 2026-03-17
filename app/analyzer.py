from app.rules import RULES


def detect_issues(content: str):
    found_issues = []

    lowered_content = content.lower()

    for rule in RULES:
        if rule["pattern"].lower() in lowered_content:
            found_issues.append({
                "title": rule["name"],
                "severity": rule["severity"],
                "risk_score": rule["risk_score"],   # 👈 חדש
                "matched_text": rule["pattern"],
                "base_description": rule["description"],
                "base_remediation": rule["remediation"]
            })

    return found_issues