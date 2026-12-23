MIN_TEMPERATURE = -50
MAX_TEMPERATURE = 50


def clamp_temperature(temperature: int) -> int:
    return max(MIN_TEMPERATURE, min(temperature, MAX_TEMPERATURE))


def classify_temperature(temperature: int) -> str:
    if temperature >= 30:
        return "hot"
    if temperature < 10:
        return "cold"
    return "mild"


def build_temperature_report(city: str, temperature: int) -> str:
    clamped_temperature = clamp_temperature(temperature)
    category = classify_temperature(clamped_temperature)
    return f"{city}: {clamped_temperature} degrees ({category})"


print(build_temperature_report("Aurora", 75))
print(build_temperature_report("Lagoon", 22))
print(build_temperature_report("Frosthaven", -80))
