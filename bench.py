"""Scoring engine. No UI code and no network code here."""
import re

CHECKS = {
    "exact": lambda answer, value: answer.strip().lower() == value.lower(),
    "contains": lambda answer, value: value.lower() in answer.lower(),
    "not_contains": lambda answer, value: value.lower() not in answer.lower(),
    "regex": lambda answer, value: re.search(value, answer) is not None,
}

def score(case, answer):
    if answer is None:
        return False  # a missing answer is a fail
    return CHECKS[case["check"]](answer, case["value"])

def run(cases, answers):
    """cases: list of {id, prompt, check, value}; answers: {model: {case_id: text}}."""
    return {model: {c["id"]: score(c, got.get(c["id"])) for c in cases}
            for model, got in answers.items()}

def leaderboard(results):
    rows = [(model, sum(r.values()), len(r)) for model, r in results.items()]
    return sorted(rows, key=lambda row: -row[1])
