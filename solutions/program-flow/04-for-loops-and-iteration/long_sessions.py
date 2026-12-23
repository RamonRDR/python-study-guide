study_minutes = [25, 40, 15, 50]
long_sessions = []

for minutes in study_minutes:
    if minutes >= 30:
        long_sessions.append(minutes)

print(long_sessions)
print(len(long_sessions))
