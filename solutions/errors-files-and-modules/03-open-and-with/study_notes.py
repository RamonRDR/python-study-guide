topics = ["exceptions", "files", "context managers"]
file_name = "study_notes.txt"

# "w" creates the file, or empties an old one, so every run starts equal.
with open(file_name, "w", encoding="utf-8") as notes:
    for topic in topics:
        notes.write(topic + "\n")

# "a" keeps the three topics and writes after them.
with open(file_name, "a", encoding="utf-8") as notes:
    notes.write("encodings\n")

with open(file_name, "r", encoding="utf-8") as notes:
    for line in notes:
        print(line.rstrip("\n"))
