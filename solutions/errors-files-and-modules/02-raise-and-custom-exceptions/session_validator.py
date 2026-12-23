class StudySessionError(Exception):
    """Report invalid data of a study session."""


def parse_minutes(text: str) -> int:
    try:
        return int(text)
    except ValueError as error:
        raise StudySessionError("minutes must be an integer") from error


def validate_session(minutes: int, topic: str) -> tuple[int, str]:
    if minutes <= 0:
        raise ValueError("minutes must be greater than zero")
    if not topic.strip():
        raise StudySessionError("topic must not be empty")
    return minutes, topic


cases = [("30", "exceptions"), ("0", "exceptions"), ("30", "   "), ("half", "exceptions")]

for minutes_text, topic in cases:
    try:
        session = validate_session(parse_minutes(minutes_text), topic)
    except ValueError as error:
        print("Invalid value:", error)
    except StudySessionError as error:
        print("Invalid session:", error)
        print("  Original cause:", repr(error.__cause__))
    else:
        print("Valid session:", session)
