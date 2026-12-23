READY_SCORE = 80


def classify_score(score: int) -> str:
    if score >= READY_SCORE:
        return "ready"
    return "review"
