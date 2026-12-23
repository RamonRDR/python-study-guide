events = ["ready", "skip", "running", "done", "running"]

for position, event in enumerate(events, start=1):
    if event == "skip":
        continue

    match event:
        case "ready" | "running":
            print(f"{position}: {event}")
        case "done":
            print(f"Done at position {position}")
            break
        case _:
            print(f"{position}: unknown event {event}")
else:
    print("No done event")
