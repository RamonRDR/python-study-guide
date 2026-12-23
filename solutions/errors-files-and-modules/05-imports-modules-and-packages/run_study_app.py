from study_app.formatting import format_result
from study_app.grading import classify_score


def main() -> None:
    results = {"imports": 91, "packages": 80, "relative imports": 67}
    for topic, score in results.items():
        print(format_result(topic, classify_score(score)))


if __name__ == "__main__":
    main()
