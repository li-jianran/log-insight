"""Extract problem lines from a log with plain code, then ask the LLM to explain them."""
import re

from .llm_client import ask_llm, parse_json

ISSUE_PATTERN = re.compile(r"\b(WARN|ERROR|CRITICAL)\b")

SYSTEM = (
    "You are a software test engineer analysing application logs. "
    "Reply with JSON only, no extra text, with keys: "
    "summary (string), probable_root_cause (string), "
    "suggested_checks (list of strings), severity (low|medium|high)."
)

MOCK_RESULT = {
    "summary": "(mock) Payment gateway timed out and the order was rolled back.",
    "probable_root_cause": "(mock) Slow payment gateway response exceeded the retry budget.",
    "suggested_checks": ["(mock) Check gateway latency dashboard", "(mock) Review retry/timeout config"],
    "severity": "high",
}


def extract_issues(text: str) -> list[str]:
    return [line for line in text.splitlines() if ISSUE_PATTERN.search(line)]


def analyze(path: str, mock: bool = False) -> dict:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    issues = extract_issues(text)
    if not issues:
        return {"issue_count": 0, "issues": [], "analysis": None}
    if mock:
        analysis = MOCK_RESULT
    else:
        analysis = parse_json(ask_llm(SYSTEM, "Analyse these log lines:\n" + "\n".join(issues)))
    return {"issue_count": len(issues), "issues": issues, "analysis": analysis}
