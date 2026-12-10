"""Сохранение и загрузка JSON с проверкой согласованности."""
import json
import os

from tasks import make_task


def save_tasks(tasks, path):
    temp = f"{path}.tmp"
    with open(temp, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)
    os.replace(temp, path)


def load_tasks(path):
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("ожидается список задач")
        tasks = [make_task(t["id"], t["title"], t["deadline"],
                           t["priority"], t["done"]) for t in data]
    except FileNotFoundError:
        return []
    except (ValueError, KeyError, TypeError) as error:
        raise ValueError(f"Файл данных повреждён: {error}") from None
    if len({t["id"] for t in tasks}) != len(tasks):
        raise ValueError("Файл данных повреждён: повторяющиеся ID")
    return tasks
