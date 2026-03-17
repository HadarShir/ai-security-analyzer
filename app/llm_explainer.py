import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def explain_issue(issue: dict):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return {
            "explanation": issue["base_description"],
            "remediation": issue["base_remediation"]
        }

    prompt = f"""
You are a cybersecurity expert.

Explain the following security issue clearly and briefly.

Issue: {issue['title']}
Severity: {issue['severity']}
Matched text: {issue['matched_text']}

Provide:
1. Explanation - why this is dangerous
2. Remediation - how to fix it

Return ONLY valid JSON in this exact format:
{{
  "explanation": "...",
  "remediation": "..."
}}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a cybersecurity assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2
        )

        content = response.choices[0].message.content.strip()
        parsed = json.loads(content)

        return {
            "explanation": parsed.get("explanation", issue["base_description"]),
            "remediation": parsed.get("remediation", issue["base_remediation"])
        }

    except Exception as e:
        print("AI error:", repr(e))
        return {
            "explanation": issue["base_description"],
            "remediation": issue["base_remediation"]
        }