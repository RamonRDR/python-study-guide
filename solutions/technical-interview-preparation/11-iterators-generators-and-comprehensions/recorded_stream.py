from collections.abc import Iterable, Iterator


def recorded(values: Iterable[int], consumed: list[int]) -> Iterator[int]:
    for value in values:
        consumed.append(value)
        yield value


def eligible_rows(rows: Iterable[int], minimum: int) -> Iterator[int]:
    for row in rows:
        if row >= minimum:
            yield row


consumed: list[int] = []
stream = eligible_rows(recorded([0, 3, 1, 4], consumed), 3)
print("Before next:", consumed)
print("First:", next(stream), "consumed:", consumed)
print("Rest:", list(stream), "consumed:", consumed)
print("Exhausted:", list(stream), next(stream, "no more values"))
print("Empty input:", list(eligible_rows([], 3)))
