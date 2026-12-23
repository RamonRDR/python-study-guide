def calculate_total_pages(chapters: list[int]) -> int:
    return sum(chapters)


def classify_reading(total_pages: int) -> str:
    if total_pages >= 100:
        return "long"
    return "short"


def build_reading_summary(book: str, chapters: list[int]) -> str:
    total_pages = calculate_total_pages(chapters)
    category = classify_reading(total_pages)
    return f"{book}: {total_pages} pages ({category})"


print(build_reading_summary("Python Notes", [35, 40, 45]))
