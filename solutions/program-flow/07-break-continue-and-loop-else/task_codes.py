task_codes = ["A10", "B20", "SKIP", "C30", "STOP", "D40"]

for task_code in task_codes:
    if task_code == "SKIP":
        continue
    if task_code == "STOP":
        break
    print(task_code)
else:
    print("All tasks processed")
