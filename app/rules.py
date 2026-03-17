RULES = [
    {
        "name": "Using latest image tag",
        "pattern": "latest",
        "severity": "Medium",
        "risk_score": 6,
        "description": "Using the 'latest' tag may lead to unpredictable and insecure builds.",
        "remediation": "Use a fixed and explicit image version such as node:18-alpine."
    },
    {
        "name": "Open access to the internet",
        "pattern": "0.0.0.0/0",
        "severity": "High",
        "risk_score": 9,
        "description": "This configuration exposes a service to the entire internet.",
        "remediation": "Restrict access to specific trusted IP ranges."
    },
    {
        "name": "Hardcoded password",
        "pattern": "password",
        "severity": "High",
        "risk_score": 9,
        "description": "Hardcoded credentials may be exposed and abused by attackers.",
        "remediation": "Use environment variables or a secrets manager instead of storing passwords in plain text."
    },
    {
        "name": "Privileged container",
        "pattern": "privileged: true",
        "severity": "High",
        "risk_score": 9,
        "description": "Privileged containers have elevated access to the host and increase security risk.",
        "remediation": "Avoid privileged mode unless strictly necessary."
    },
    {
        "name": "Running as root",
        "pattern": "USER root",
        "severity": "Medium",
        "risk_score": 6,
        "description": "Running containers as root increases the blast radius in case of compromise.",
        "remediation": "Use a non-root user whenever possible."
    }
]