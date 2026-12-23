course = {"title": "Python basics", "level": "beginner"}
planned_topics = ["lists", "tuples", "dictionaries"]
checkpoint = (3, 45)
completed_topics = {"variables", "strings"}

planned_topics.append("sets")
completed_topics.add("strings")

print("Course:", course["title"])
print("Next topic:", planned_topics[0])
print("Planned topics:", planned_topics)
print("Checkpoint chapter:", checkpoint[0])
print("Checkpoint minutes:", checkpoint[1])
print("Strings completed:", "strings" in completed_topics)
print("Completed count:", len(completed_topics))
