class StudyGroup:
    category = "study"

    def __init__(self, label: str) -> None:
        if not isinstance(label, str) or not label.strip():
            raise ValueError("label must be a nonblank string")
        self.label = label
        self.members: list[str] = []

    def add(self, member: str) -> None:
        self.members.append(member)

    def __len__(self) -> int:
        return len(self.members)

    def __str__(self) -> str:
        return f"{self.label}: {len(self)}"

    def __repr__(self) -> str:
        return f"StudyGroup(label={self.label!r}, members={self.members!r})"


python, sql = StudyGroup("Python"), StudyGroup("SQL")
python.add("Mina")
print(len(python), len(sql))
print("Same members list:", python.members is sql.members)
print("Same category:", python.category is sql.category, "category" in vars(python))

for label in ("", "   "):
    try:
        StudyGroup(label)
    except ValueError as error:
        print(repr(label), "rejected:", error)

print(str(python))
print(repr(python))
