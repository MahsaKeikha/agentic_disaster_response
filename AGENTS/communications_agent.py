from AGENTS.review import prepare_review

ROLE = "communications planning"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
