from AGENTS.review import prepare_review

ROLE = "shelter and population support"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
