backlog = ["strings", "numbers", "lists"]

backlog[1] = "numeric tools"
backlog.append("tuples")
backlog.extend(["dictionaries", "sets"])
backlog.insert(0, "variables")

print("Lists count:", backlog.count("lists"))
print("Tuples index:", backlog.index("tuples"))

backlog.remove("numeric tools")
removed_topic = backlog.pop()
print("Removed:", removed_topic)
print("Backlog:", backlog)

backlog_copy = backlog.copy()
backlog_copy.reverse()
print("Copy:", backlog_copy)
print("Original after the reversal:", backlog)
