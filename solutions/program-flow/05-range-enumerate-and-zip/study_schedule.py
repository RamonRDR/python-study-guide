topics = ["strings", "collections", "flow"]
minutes = [20, 35, 30]

for number, (topic, duration) in enumerate(zip(topics, minutes, strict=True), start=1):
    print(f"{number}. {topic} - {duration} min")

for remaining in range(3, 0, -1):
    print(remaining)
print("Start")
