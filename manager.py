import json
import os

# ---------------- НАСТРОЙКИ ----------------

FILE_NAME = "tasks.json"

# ---------------- РАБОТА С ФАЙЛОМ ----------------

def load_tasks():
    """
    Загружает задачи из файла.
    Если файла нет — возвращает пустой список.
    """
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    """
    Сохраняет список задач в файл.
    """
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


# ---------------- ЛОГИКА ЗАДАЧ ----------------

def show_tasks(tasks):
    """
    Выводит все задачи на экран.
    """
    if not tasks:
        print("\n📭 Задач пока нет\n")
        return

    print("\n📋 Список задач:")
    for index, task in enumerate(tasks, start=1):
        status = "✅" if task["done"] else "❌"
        print(f"{index}. {status} {task['title']}")
    print()


def add_task(tasks):
    """
    Добавляет новую задачу.
    """
    title = input("Введите название задачи: ")

    task = {
        "title": title,
        "done": False
    }

    tasks.append(task)
    save_tasks(tasks)
    print("✅ Задача добавлена\n")


def complete_task(tasks):
    """
    Отмечает задачу как выполненную.
    """
    show_tasks(tasks)
    try:
        number = int(input("Введите номер выполненной задачи: "))
        tasks[number - 1]["done"] = True
        save_tasks(tasks)
        print("🎉 Задача выполнена\n")
    except (IndexError, ValueError):
        print("⚠ Неверный ввод\n")


def delete_task(tasks):
    """
    Удаляет задачу.
    """
    show_tasks(tasks)
    try:
        number = int(input("Введите номер задачи для удаления: "))
        removed = tasks.pop(number - 1)
        save_tasks(tasks)
        print(f"🗑 Задача '{removed['title']}' удалена\n")
    except (IndexError, ValueError):
        print("⚠ Неверный ввод\n")


# ---------------- МЕНЮ ----------------

def menu():
    print("📌 МЕНЕДЖЕР ЗАДАЧ")
    print("1 — Показать задачи")
    print("2 — Добавить задачу")
    print("3 — Выполнить задачу")
    print("4 — Удалить задачу")
    print("5 — Выход")


# ---------------- ЗАПУСК ----------------

def main():
    tasks = load_tasks()

    while True:
        menu()
        choice = input("Выберите действие: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("👋 До свидания!")
            break
        else:
            print("⚠ Неизвестная команда\n")


main()
