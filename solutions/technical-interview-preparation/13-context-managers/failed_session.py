from contextlib import contextmanager


@contextmanager
def managed_session(events: list[str], can_open: bool = True):
    if not can_open:
        raise ConnectionError("could not open")
    events.append("open")
    try:
        yield events
    finally:
        events.append("close")


def session_with_finally(events: list[str]) -> None:
    events.append("open")
    try:
        events.append("work")
    finally:
        events.append("close")


events: list[str] = []
try:
    with managed_session(events) as session:
        session.append("work")
        raise RuntimeError("failure in the body")
except RuntimeError as error:
    print("Propagated:", error)
print(events, "closed", events.count("close"), "time")

events = []
try:
    with managed_session(events, can_open=False):
        events.append("work")
except ConnectionError as error:
    print("Propagated:", error)
print(events)

events = []
session_with_finally(events)
print(events)
