"""Логика задач: добавление, выполнение, удаление, фильтрация."""
from datetime import date

PRIORITIES = {"high": 1, "medium": 2, "low": 3}


def make_task(task_id, title, deadline, priority, done=False):
    """Проверяет данные и создаёт задачу (словарь)."""
    if type(task_id) is not int or task_id < 1:
        raise ValueError("ID должен быть положительным целым числом")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Название не может быть пустым")
    if priority not in PRIORITIES:
        raise ValueError("Приоритет: high, medium или low")
    try:
        if date.fromisoformat(deadline).isoformat() != deadline:
            raise ValueError
    except (TypeError, ValueError):
        raise ValueError("Срок: существующая дата ГГГГ-ММ-ДД") from None
    if type(done) is not bool:
        raise ValueError("Статус должен быть true или false")
    return {"id": task_id, "title": title.strip(), "deadline": deadline,
            "priority": priority, "done": done}


def add_task(tasks, title, deadline, priority):
    new_id = max((t["id"] for t in tasks), default=0) + 1
    task = make_task(new_id, title, deadline, priority)
    tasks.append(task)
    return task


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise ValueError(f"Задача {task_id} не найдена")


def complete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    if task["done"]:
        raise ValueError("Задача уже выполнена")
    task["done"] = True


def delete_task(tasks, task_id):
    tasks.remove(find_task(tasks, task_id))


def filter_tasks(tasks, priority=None, done=None):
    """Фильтр по приоритету и статусу; сортировка по сроку и приоритету."""
    if priority is not None and priority not in PRIORITIES:
        raise ValueError("Приоритет: high, medium или low")
    found = [t for t in tasks
             if (priority is None or t["priority"] == priority)
             and (done is None or t["done"] == done)]
    return sorted(found, key=lambda t: (t["deadline"], PRIORITIES[t["priority"]]))
