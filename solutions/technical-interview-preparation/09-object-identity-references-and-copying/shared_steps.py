from copy import copy, deepcopy

steps = ["draft"]
original = {"today": steps, "tomorrow": steps}
shallow = copy(original)
deep = deepcopy(original)

print("Shallow, new dictionary:", shallow is not original)
print("Shallow, same list:", shallow["today"] is original["today"])
print("Deep, same list:", deep["today"] is original["today"])
print("Deep, one list in the two keys:", deep["today"] is deep["tomorrow"])

deep["today"].append("review")
print("Original after a change in deep:", original)
print("Deep:", deep)

shallow["today"].append("publish")
print("Original after a change in shallow:", original)
