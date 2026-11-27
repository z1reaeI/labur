import json
from pathlib import Path

from analysis import validate_todos, completion_counts, top_users, select_tasks
BASE_DIR = Path(__file__).resolve().parent
def main():
    input_path = BASE_DIR / "todos.json"
    leaders_path = BASE_DIR / "leaders.json"
    selected_path = BASE_DIR / "selected.json"
    try:
        with open(input_path, "r", encoding="utf-8") as file:
            todos = json.load(file)
        validate_todos(todos)
        counts = completion_counts(todos)
        leaders = top_users(counts)
        leader_tasks = [
            todo for todo in todos
            if todo["userId"] in leaders and todo["completed"]
        ]
        user_id = read_positive_int("Введите user_id: ")
        parameter = read_nonnegative_int("Введите минимальную длину названия: ")
        selected = select_tasks(todos, user_id, parameter)

        with open(leaders_path, "w", encoding="utf-8") as file:
            json.dump(leader_tasks, file, ensure_ascii=False, indent=2)
        with open(selected_path, "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=2)

        print(f"Количество выполненных задач: {counts}")
        print(f"Лидеры: {leaders}")
        print(f"Задачи лидеров сохранены: {leaders_path.name}")
        print(f"Выбранные задачи сохранены: {selected_path.name}")

    except FileNotFoundError as error:
        print(f"Файл не найден: {error.filename}")
    except UnicodeDecodeError as error:
        print(f"Ошибка кодировки: {error}")
    except json.JSONDecodeError as error:
        print(f"Некорректный JSON: {error}")
    except ValueError as error:
        print(f"Ошибка структуры данных: {error}")
    except OSError as error:
        print(f"Ошибка доступа к файлу: {error}")
def read_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Введите положительное целое число.")
def read_nonnegative_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print("Введите целое неотрицательное число.")


if __name__ == "__main__":
    main()
