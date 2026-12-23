measurements = [12.5, -3.2, 8.75, 4.0]

minimum = min(measurements)
maximum = max(measurements)
total = sum(measurements)

print("Minimum:", minimum)
print("Maximum:", maximum)
print("Total:", total)
print("Minimum magnitude:", abs(minimum))
print("Rounded total:", round(total, 1))
print("Range width:", maximum - minimum)

empty_measurements = []
print("Empty minimum:", min(empty_measurements, default=None))
print("Empty maximum:", max(empty_measurements, default=None))
