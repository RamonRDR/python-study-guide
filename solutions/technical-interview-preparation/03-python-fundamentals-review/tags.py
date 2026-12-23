def add_tag(tags: list[str], tag: str) -> list[str]:
    return [*tags, tag]


original = ["python"]
result = add_tag(original, "testing")
print(original, result)
print(add_tag([], "testing"))
print(add_tag(["python"], "python"))
