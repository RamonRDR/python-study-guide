from collections.abc import Callable, Iterable


def progress_report(learner: str, load_completed: Callable[[str], Iterable[int]]) -> dict[str, int]:
    if not isinstance(learner, str) or not learner.strip():
        raise ValueError("learner must be nonblank text")
    completed = set()
    for lesson_id in load_completed(learner):
        if type(lesson_id) is not int or lesson_id < 1:
            raise ValueError("invalid lesson identifier")
        completed.add(lesson_id)
    return {"completed": len(completed)}


def unavailable_storage(learner: str) -> list[int]:
    raise ConnectionError("storage is unavailable")


print("Repeated lessons:", progress_report("learner-a", lambda learner: [1, 2, 2]))
print("No lessons:", progress_report("learner-a", lambda learner: []))
for name, learner, loader in (
    ("invalid ID", "learner-a", lambda learner: [0]),
    ("blank learner", " ", lambda learner: [1]),
    ("storage failure", "learner-a", unavailable_storage),
):
    try:
        progress_report(learner, loader)
    except (ValueError, ConnectionError) as error:
        print(f"{name}: {type(error).__name__}, {error}")
