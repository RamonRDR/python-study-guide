"""Write the quiz answer pages, in three languages, from the canonical quiz records.

Run it again after a change in the quiz bank. With --check, it only reports stale pages.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
TARGET = "solutions/quizzes"
PAGES = {"en": "README.md", "pt-BR": "README.pt-BR.md", "es": "README.es.md"}
SELECTOR = "[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)"
TEXTS = {
    "en": {
        "index": "Quiz answers",
        "page": "quiz answers",
        "index_intro": "Each page has the questions of one module, the right answer and the reason. "
        "Answer the question first, and use the page to check your work.",
        "page_intro": "Answer each question before you read the line of the answer. "
        "The questions come from the [quiz bank]({bank}).",
        "answer": "Answer",
        "output": "Answer, the exact output",
        "why": "Why",
        "lesson": "Lesson",
        "true": "true",
        "false": "false",
        "count": "{number} questions",
    },
    "pt-BR": {
        "index": "Respostas dos quizzes",
        "page": "respostas dos quizzes",
        "index_intro": "Cada página tem as perguntas de um módulo, a resposta certa e o motivo. "
        "Responda à pergunta primeiro e use a página para conferir.",
        "page_intro": "Responda a cada pergunta antes de ler a linha da resposta. "
        "As perguntas vêm do [banco de quizzes]({bank}).",
        "answer": "Resposta",
        "output": "Resposta, a saída exata",
        "why": "Por quê",
        "lesson": "Aula",
        "true": "verdadeiro",
        "false": "falso",
        "count": "{number} perguntas",
    },
    "es": {
        "index": "Respuestas de los cuestionarios",
        "page": "respuestas de los cuestionarios",
        "index_intro": "Cada página tiene las preguntas de un módulo, la respuesta correcta y el motivo. "
        "Responde primero a la pregunta y usa la página para comprobarla.",
        "page_intro": "Responde a cada pregunta antes de leer la línea de la respuesta. "
        "Las preguntas vienen del [banco de cuestionarios]({bank}).",
        "answer": "Respuesta",
        "output": "Respuesta, la salida exacta",
        "why": "Por qué",
        "lesson": "Lección",
        "true": "verdadero",
        "false": "falso",
        "count": "{number} preguntas",
    },
}


def load(path: str) -> dict:
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def prose(text: str) -> str:
    """Escape the characters that Markdown would treat as formatting, outside code spans."""
    parts = re.split(r"(`[^`]+`)", text)
    return "".join(
        part if index % 2 else re.sub(r"([\\*_<\[\]])", r"\\\1", part)
        for index, part in enumerate(parts)
    )


def fenced(text: str, language: str) -> list[str]:
    return [f"```{language}", text.rstrip("\n"), "```", ""]


def question(record: dict, chapter: dict, locale: str) -> list[str]:
    texts = TEXTS[locale]
    lines = [f"## `{record['id'].removeprefix('quiz.')}`", ""]
    lines += [prose(record["prompt"][locale]), ""]
    if "code" in record:
        lines += fenced(record["code"], "python")

    answer = record["answer"]
    if "choices" in record:
        choices = {choice["id"]: prose(choice["text"][locale]) for choice in record["choices"]}
        lines += [f"- {text}" for text in choices.values()] + [""]
        lines += [f"**{texts['answer']}:** {choices[answer['choice_id']]}", ""]
    elif record["type"] == "true_false":
        lines += [f"**{texts['answer']}:** {texts['true' if answer['value'] else 'false']}", ""]
    elif record["type"] == "output_prediction":
        lines += [f"**{texts['output']}:**", ""] + fenced(answer["accepted"][0], "text")
    else:
        lines += [f"**{texts['answer']}:** `{answer['accepted'][0]}`", ""]

    lesson = f"[{chapter['title'][locale]}](../../../{chapter['content'][locale]})"
    lines += [f"**{texts['why']}:** {prose(record['explanation'][locale])}", ""]
    lines += [f"**{texts['lesson']}:** {lesson}", ""]
    return lines


def build_pages() -> dict[str, str]:
    """Return the text of every page by its path in the repository."""
    pages: dict[str, str] = {}
    modules = load("curriculum/manifest.json")["modules"]
    for locale, filename in PAGES.items():
        texts = TEXTS[locale]
        index = [f"# {texts['index']}", "", SELECTOR, "", texts["index_intro"], ""]
        for module in modules:
            body, count = [], 0
            for chapter in module["chapters"]:
                for quiz_id in chapter["quiz_ids"]:
                    record = load(f"quizzes/questions/{quiz_id}.json")
                    body += question(record, chapter, locale)
                    count += 1
            if not count:
                continue
            title = module["title"][locale]
            folder = module["chapters"][0]["content"]["en"].split("/")[0]
            intro = texts["page_intro"].format(bank=f"../../../quizzes/{filename}")
            page = [f"# {title}: {texts['page']}", "", SELECTOR, "", intro, "", *body]
            pages[f"{TARGET}/{folder}/{filename}"] = "\n".join(page).rstrip("\n") + "\n"
            number = texts["count"].format(number=count)
            index.append(f"- [{title}]({folder}/{filename}): {number}")
        pages[f"{TARGET}/{filename}"] = "\n".join(index) + "\n"
    return pages


def stale_pages(pages: dict[str, str]) -> list[str]:
    """Return pages that are missing, different or no longer generated."""
    published = {
        path.relative_to(ROOT).as_posix(): path.read_text(encoding="utf-8")
        for path in (ROOT / TARGET).rglob("*.md")
    }
    paths = sorted(pages.keys() | published.keys())
    return [path for path in paths if pages.get(path) != published.get(path)]


def main(arguments: list[str]) -> int:
    pages = build_pages()
    stale = stale_pages(pages)
    if arguments == ["--check"]:
        for path in stale:
            print(f"Stale quiz answer page: {path}")
        return 1 if stale else 0
    if arguments:
        print("Usage: python scripts/write_quiz_answers.py [--check]")
        return 2
    for path in stale:
        if path in pages:
            (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / path).write_text(pages[path], encoding="utf-8", newline="\n")
        else:
            print(f"This page is no longer generated, delete it: {path}")
    print(f"{len(pages)} quiz answer pages, {len(stale)} updated.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
