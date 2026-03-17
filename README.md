
# 🔐 AI Security Misconfiguration Analyzer

A lightweight AI-powered tool that detects security misconfigurations in configuration files and explains the risks using LLMs.

---

## 🚀 Overview

This project analyzes configuration snippets (e.g., Dockerfiles, cloud configs, or generic text) to identify common security issues such as:

- Hardcoded credentials  
- Open network access  
- Running containers as root  
- Use of latest/unpinned versions  
- Privileged containers  

It combines **rule-based detection** with **AI-generated explanations** to provide clear and actionable insights.

---

## 🧠 Features

- 🔍 Rule-based detection of common security misconfigurations  
- 🤖 AI-powered explanations and remediation suggestions (via LLM API)  
- 🧪 Built-in test suite using pytest  
- ⚙️ REST API built with FastAPI  
- 📊 Risk scoring system with normalized percentage and severity level  

---

## 📊 Risk Scoring

Each detected issue is assigned a `risk_score` based on its severity:

| Severity | Score |
|----------|------|
| Low      | 3    |
| Medium   | 6    |
| High     | 9    |

The system calculates:

- **Total Risk Score** — sum of all detected issues  
- **Normalized Risk Score (%)** — relative to maximum possible risk  
- **Risk Level** — Low / Medium / High / Critical  

---

## 🧩 Example Output

```json
{
  "issues": [
    {
      "title": "Running as root",
      "severity": "Medium",
      "risk_score": 6,
      "matched_text": "USER root",
      "explanation": "Running containers as root increases security risk.",
      "remediation": "Use a non-root user."
    }
  ],
  "summary": "Detected 1 potential security issue(s).",
  "total_risk_score": 6,
  "normalized_risk_score": 15.3,
  "risk_level": "Low"
}
````

---

## ⚙️ Installation

```bash
git clone https://github.com/YOUR_USERNAME/ai-security-analyzer.git
cd ai-security-analyzer
pip install -r requirements.txt
```

---

## 🔐 Environment Setup

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_api_key_here
```

If no API key is provided, the system will use fallback explanations.

---

## ▶️ Running the Application

```bash
uvicorn app.main:app --reload
```

Then open:

```
http://127.0.0.1:8000/docs
```

---

## 🧪 Running Tests

```bash
pytest
```

---

## 🧱 Project Structure

```
ai-security-analyzer/
│
├── app/
│   ├── main.py
│   ├── analyzer.py
│   ├── rules.py
│   ├── models.py
│   └── llm_explainer.py
│
├── tests/
├── samples/
├── requirements.txt
└── README.md
```

---

## 👩‍💻 Author

Hadar Shir
B.Sc. Information Systems & Software Engineering
Ben-Gurion University


