from app.analyzer import detect_issues


def test_detect_latest_tag():
    content = "FROM node:latest"

    issues = detect_issues(content)

    assert len(issues) == 1
    assert issues[0]["title"] == "Using latest image tag"


def test_detect_open_internet_access():
    content = "security_group: 0.0.0.0/0"

    issues = detect_issues(content)

    assert len(issues) == 1
    assert issues[0]["title"] == "Open access to the internet"


def test_detect_multiple_issues():
    content = """
    FROM node:latest
    USER root
    security_group: 0.0.0.0/0
    """

    issues = detect_issues(content)
    titles = [issue["title"] for issue in issues]

    assert len(issues) == 3
    assert "Using latest image tag" in titles
    assert "Running as root" in titles
    assert "Open access to the internet" in titles


def test_detect_no_issues():
    content = """
    FROM node:18-alpine
    USER appuser
    allowed_ip: 192.168.1.10
    """

    issues = detect_issues(content)

    assert len(issues) == 0


def test_detect_hardcoded_password():
    content = 'password = "123456"'

    issues = detect_issues(content)

    assert len(issues) == 1
    assert issues[0]["title"] == "Hardcoded password"