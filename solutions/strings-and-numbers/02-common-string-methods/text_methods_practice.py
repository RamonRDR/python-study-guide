raw_text = "  Python,practice,python  "

print(f"Original: [{raw_text}]")

clean_text = raw_text.strip()
print("Clean:", clean_text)

lowercase_text = clean_text.lower()
print("Lowercase:", lowercase_text)
print("Python count:", lowercase_text.count("python"))

print("Replaced:", clean_text.replace(",", " | "))
print("Starts with Python:", clean_text.startswith("Python"))
print("Ends with python:", clean_text.endswith("python"))

parts = clean_text.split(",")
print("Parts:", parts)
print("Joined:", " -> ".join(parts))
