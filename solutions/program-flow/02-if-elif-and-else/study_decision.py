minutes = 42
completed = True
has_notes = False

if completed:
    print("Session completed")

if has_notes:
    print("Notes available")

if minutes >= 60:
    duration = "Long"
elif minutes >= 30:
    duration = "Medium"
else:
    duration = "Short"

print("Duration:", duration)
