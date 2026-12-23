record = {
    "name": "Mina",
    "track": "Python",
    "level": "beginner",
}

print("Name:", record["name"])
print("City:", record.get("city", "not provided"))

record["level"] = "intermediate"
record["active"] = True
record["topics"] = ["lists", "tuples"]
record["topics"].append("dictionaries")
print("Entries:", len(record))
print("Has track:", "track" in record)

removed_active = record.pop("active")
print("Removed active:", removed_active)
print("Keys:", list(record.keys()))
print("Values:", list(record.values()))

record_copy = record.copy()
record_copy["level"] = "advanced"
print("Original:", record)
print("Copy:", record_copy)
