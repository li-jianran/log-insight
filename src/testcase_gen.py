"""Turn a requirement into structured test cases, then render a Robot Framework file."""
from .llm_client import ask_llm, parse_json

SYSTEM = (
    "You are a software test engineer. From the requirement, write test cases. "
    "Reply with a JSON list only. Each item has keys: "
    "title (string), steps (list of strings), expected (string)."
)

MOCK_CASES = [
    {"title": "Login succeeds with valid credentials", "steps": ["Open login page", "Enter valid email and password", "Submit"], "expected": "User is redirected to the home page"},
    {"title": "Account locks after 5 wrong passwords", "steps": ["Enter wrong password 5 times"], "expected": "Account is locked for 15 minutes"},
]


def generate(requirement_path: str, mock: bool = False) -> list[dict]:
    with open(requirement_path, encoding="utf-8") as f:
        requirement = f.read()
    if mock:
        return MOCK_CASES
    return parse_json(ask_llm(SYSTEM, requirement))


def to_robot(cases: list[dict]) -> str:
    lines = ["*** Test Cases ***"]
    for case in cases:
        lines.append(case["title"])
        lines.append(f"    [Documentation]    Expected: {case['expected']}")
        for step in case["steps"]:
            lines.append(f"    Log    {step}")
        lines.append("")
    return "\n".join(lines)
