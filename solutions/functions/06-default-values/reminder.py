def build_reminder(task: str, priority: str = "normal", done: bool = False) -> str:
    status = "done" if done else "pending"
    return f"{task} | priority: {priority} | {status}"


def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


print(build_reminder("Study Python"))
print(build_reminder("Review functions", priority="high"))

first_tags = add_tag("python")
second_tags = add_tag("functions")
print(first_tags)
print(second_tags)
