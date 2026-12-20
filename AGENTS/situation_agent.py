from AGENTS.review import prepare_review

ROLE = "situational awareness"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
