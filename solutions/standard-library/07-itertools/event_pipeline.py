from itertools import chain, groupby, islice, pairwise


def classify(previous: int, current: int) -> str:
    if current > previous:
        return "up"
    if current < previous:
        return "down"
    return "same"


pages = [[10, 12, 15], [15, 15, 11], [9, 9], [14, 20]]
measurements = chain.from_iterable(pages)

# list() materializes only eight values here. The rest was not read yet.
preview = list(islice(measurements, 8))
print("Preview:", preview)

# The preview consumed its values, so put them back in front of the rest.
complete = chain(preview, measurements)

changes = (classify(previous, current) for previous, current in pairwise(complete))
for change, run in groupby(changes):
    print(f"{change}: {sum(1 for _ in run)}")
