def parse_score(text: str) -> int | None:
    try:
        score = int(text)
    except ValueError:
        return None
    else:
        return score
    finally:
        print(f"Checked: {text!r}")


for text in ["85", "ninety", " 70 "]:
    score = parse_score(text)
    if score is None:
        print("Invalid score")
    else:
        print("Score:", score)
