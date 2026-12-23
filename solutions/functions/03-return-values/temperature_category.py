def classify_temperature(temperature):
    if temperature >= 30:
        return "hot"
    if temperature >= 18:
        return "mild"
    return "cold"


first_category = classify_temperature(34)
second_category = classify_temperature(22)
third_category = classify_temperature(10)

print(first_category)
print(second_category)
print(third_category)
