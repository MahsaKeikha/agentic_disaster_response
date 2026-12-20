from AGENTS.review import prepare_review

ROLE = "recovery and review"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
