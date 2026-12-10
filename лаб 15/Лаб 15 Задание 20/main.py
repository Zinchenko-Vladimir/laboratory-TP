"""Консольный интерфейс персонального планировщика."""
from storage import load_tasks, save_tasks
from tasks import add_task, complete_task, delete_task, filter_tasks

DATA_FILE = "data.json"
MENU = "\n1-Добавить 2-Список 3-Фильтр 4-Выполнить 5-Удалить 0-Выход"


def show(tasks):
    if not tasks:
        print("Задач нет")
    for t in tasks:
        mark = "x" if t["done"] else " "
        print(f"[{mark}] {t['id']}. {t['title']} | {t['deadline']} | {t['priority']}")


def read_id():
    text = input("ID: ").strip()
    if not text.isdecimal():
        raise ValueError("ID должен быть числом")
    return int(text)


def main():
    try:
        tasks = load_tasks(DATA_FILE)
    except (ValueError, OSError) as error:
        print(error)
        return
    while True:
        print(MENU)
        choice = input("> ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                add_task(tasks, input("Название: "),
                         input("Срок (ГГГГ-ММ-ДД): ").strip(),
                         input("Приоритет (high/medium/low): ").strip())
            elif choice == "2":
                show(filter_tasks(tasks))
                continue
            elif choice == "3":
                priority = input("Приоритет (Enter - любой): ").strip() or None
                status = input("Статус (1-готово, 0-нет, Enter - любой): ").strip()
                if status not in ("", "0", "1"):
                    raise ValueError("Статус: 1, 0 или Enter")
                done = None if status == "" else status == "1"
                show(filter_tasks(tasks, priority, done))
                continue
            elif choice == "4":
                complete_task(tasks, read_id())
            elif choice == "5":
                delete_task(tasks, read_id())
            else:
                print("Нет такого пункта")
                continue
            save_tasks(tasks, DATA_FILE)
            print("Готово")
        except (ValueError, OSError) as error:
            print("Ошибка:", error)


if __name__ == "__main__":
    main()
