def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")
    seen_ids = set()
    for index, todo in enumerate(data):
        if not isinstance(todo, dict):
            raise ValueError(f"Запись {index} должна быть словарём")

        for field in ("id", "userId"):
            value = todo.get(field)
            if type(value) is not int or value <= 0:
                raise ValueError(f"Поле {field} в записи {index} должно быть положительным целым числом")

        if todo["id"] in seen_ids:
            raise ValueError(f"Повторяется id: {todo['id']}")
        seen_ids.add(todo["id"])

        if not isinstance(todo.get("title"), str) or not todo["title"].strip():
            raise ValueError(f"Поле title в записи {index} должно быть непустой строкой")

        if type(todo.get("completed")) is not bool:
            raise ValueError(f"Поле completed в записи {index} должно быть логическим")
    return data
def completion_counts(todos):
    counts = {}
    for todo in todos:
        user_id = todo["userId"]
        counts.setdefault(user_id, 0)
        if todo["completed"]:
            counts[user_id] += 1
    return counts
def top_users(counts):
    if not counts:
        return []
    maximum = max(counts.values())
    if maximum == 0:
        return []
    return sorted(user_id for user_id, count in counts.items() if count == maximum)
def select_tasks(todos, user_id, parameter=None):
    if type(user_id) is not int or user_id <= 0:
        raise ValueError("user_id должен быть положительным целым числом")
    if type(parameter) is not int or parameter < 0:
        raise ValueError("Порог должен быть целым неотрицательным числом")
    return [
        todo for todo in todos
        if todo["userId"] == user_id and len(todo["title"]) >= parameter
    ]
