# Proyecto 02 · Calculadora de Calificaciones: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../practical-projects/02-grade-calculator/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

El código de abajo usa el módulo del proyecto sin cambiarlo, así que ejecútalo desde una copia de este repositorio. En tu proyecto, puedes añadir las mismas funciones al módulo y escribir las comprobaciones como pruebas.

## Solución

Archivo: [grade_extensions.py](grade_extensions.py).

```python
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "02-grade-calculator"
sys.path.insert(0, str(PROJECT))

from collections.abc import Iterable
from dataclasses import dataclass
from decimal import ROUND_CEILING, ROUND_DOWN, ROUND_HALF_UP, Decimal

from grade_calculator import (
    DEFAULT_POLICY,
    Assessment,
    GradeCalculator,
    GradePolicy,
    parse_percentage,
)

CENT = Decimal("0.01")


def average_without_lowest(scores: Iterable[Decimal | str | int]) -> Decimal:
    """Average equally weighted scores after dropping exactly one lowest score."""
    values = sorted(parse_percentage(score, "score", allow_zero=True) for score in scores)
    if len(values) < 2:
        raise ValueError("a group needs at least two scores to drop one")
    kept = values[1:]
    return (sum(kept) / len(kept)).quantize(CENT, rounding=ROUND_HALF_UP)


def required_score(calculator: GradeCalculator, target: Decimal | str | int) -> Decimal:
    """Return the score needed on the remaining weight to reach the target."""
    goal = parse_percentage(target, "target", allow_zero=True)
    remaining = calculator.remaining_weight()
    if remaining == 0:
        raise ValueError("there is no remaining weight")
    earned = sum((item.score * item.weight for item in calculator.assessments), Decimal("0"))
    # Rounding up guarantees that the answer really reaches the target.
    needed = ((goal * 100 - earned) / remaining).quantize(CENT, rounding=ROUND_CEILING)
    if needed > 100:
        raise ValueError(f"the target is impossible: it would need {needed}")
    return max(needed, Decimal("0.00"))


@dataclass(frozen=True)
class ClassSummary:
    students: int
    passed: int
    class_average: Decimal


class Gradebook:
    """Keep the students of one class under one shared policy."""

    def __init__(self, policy: GradePolicy = DEFAULT_POLICY) -> None:
        self._policy = policy
        self._calculators: dict[str, GradeCalculator] = {}

    def student(self, student_id: str) -> GradeCalculator:
        if student_id not in self._calculators:
            self._calculators[student_id] = GradeCalculator(self._policy)
        return self._calculators[student_id]

    def summary(self) -> ClassSummary:
        if not self._calculators:
            raise ValueError("the class has no students")
        reports = [calculator.final_report() for calculator in self._calculators.values()]
        average = sum(report.average for report in reports) / len(reports)
        return ClassSummary(
            students=len(reports),
            passed=sum(report.passed is True for report in reports),
            class_average=average.quantize(CENT, rounding=ROUND_HALF_UP),
        )


def final_average(
    assessments: Iterable[Assessment],
    rounding: str = ROUND_HALF_UP,
    round_each_contribution: bool = False,
) -> Decimal:
    contributions = [item.score * item.weight / 100 for item in assessments]
    if round_each_contribution:
        contributions = [value.quantize(CENT, rounding=rounding) for value in contributions]
    return sum(contributions).quantize(CENT, rounding=rounding)


print("Without the lowest:", average_without_lowest(["70", "95", "85"]))
print("Tie, only one leaves:", average_without_lowest(["70", "70", "90"]))

calculator = GradeCalculator()
calculator.add("Homework", "80", "40")
calculator.add("Midterm", "70", "30")
print("Needed for 75:", required_score(calculator, "75"))
print("Needed for 50:", required_score(calculator, "50"))
try:
    required_score(calculator, "90")
except ValueError as error:
    print("Rejected:", error)

gradebook = Gradebook()
for student_id, scores in {"student-1": ("90", "80"), "student-2": ("55", "50")}.items():
    gradebook.student(student_id).add("Project", scores[0], "50")
    gradebook.student(student_id).add("Exam", scores[1], "50")
print(gradebook.summary())

work = [Assessment.create(f"Part {n}", "60", w) for n, w in enumerate(("33.33", "33.33", "33.34"))]
work = [Assessment.create(item.name, "59.99", item.weight) for item in work]
print("Round once:", final_average(work))
print("Round each part:", final_average(work, round_each_contribution=True))
print("Each part, down:", final_average(work, ROUND_DOWN, round_each_contribution=True))
```

### Salida

```text
Without the lowest: 90.00
Tie, only one leaves: 80.00
Needed for 75: 73.34
Needed for 50: 0.00
Rejected: the target is impossible: it would need 123.34
ClassSummary(students=2, passed=1, class_average=Decimal('68.75'))
Round once: 59.99
Round each part: 59.98
Each part, down: 59.98
```

## Las decisiones

- **Nota más baja:** las notas del grupo tienen el mismo peso, y solo sale una, también en un empate. El resultado entra en la calculadora como una evaluación con el peso del grupo.
- **Objetivo:** más de 100 es imposible, y el mensaje muestra el número. Si el objetivo ya está garantizado, la respuesta es 0.
- **Clase:** la identidad del estudiante es la clave del diccionario. La política y la calculadora no saben quién es el estudiante. El resumen exige el peso completo de todos, mediante `final_report()`.
- **Redondeo:** todas las partes tienen la nota 59.99, así que la media debe ser 59.99. Redondear cada parte da otro número, porque cada una añade un pequeño error. Redondea una vez, al final, y escribe el modo en las reglas del curso.
