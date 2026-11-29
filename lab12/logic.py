from typing import Any
REQUIRED_KEYS = ("id", "title", "category", "amount", "completed")
def _is_valid_record(record: Any) -> bool:
    """Проверяет одну запись по всем правилам формата."""
    if not isinstance(record, dict):
        return False
    for key in REQUIRED_KEYS:
        if key not in record:
            return False

    rid = record["id"]
    if not isinstance(rid, int) or isinstance(rid, bool) or rid <= 0:
        return False

    title = record["title"]
    if not isinstance(title, str) or not title.strip():
        return False

    category = record["category"]
    if not isinstance(category, str) or not category.strip():
        return False

    amount = record["amount"]
    if not isinstance(amount, int) or isinstance(amount, bool) or amount < 0:
        return False

    if not isinstance(record["completed"], bool):
        return False

    return True

def validate_records(records: Any) -> None:
    """Проверяет весь список. Бросает ValueError с причиной при ошибке."""
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком.")
    seen_ids = set()
    for index, record in enumerate(records):
        if not _is_valid_record(record):
            raise ValueError(f"Запись №{index} имеет неверную структуру или типы полей.")
        if record["id"] in seen_ids:
            raise ValueError(f"Повторяющийся id: {record['id']}.")
        seen_ids.add(record["id"])

def next_id(records: list[dict]) -> int:
    """Возвращает max(id)+1 или 1 для пустого списка."""
    if not records:
        return 1
    return max(r["id"] for r in records) + 1

def add_record(records: list[dict], title: str, category: str, amount: int) -> dict:
    """Добавляет тренировку. Обрезает пробелы, статус False. Возвращает запись."""
    record = {
        "id": next_id(records),
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False,
    }
    records.append(record)
    return record


def find_records(records: list[dict], query: str) -> list[dict]:
    """Поиск по подстроке названия без учёта регистра. Не меняет исходный список."""
    q = query.strip().lower()
    if not q:
        raise ValueError("Поисковый запрос не должен быть пустым.")
    return [r for r in records if q in r["title"].lower()]

def set_completed(records: list[dict], record_id: int, completed: bool) -> bool:
    """Устанавливает статус. True при успехе, False если id не найден."""
    for r in records:
        if r["id"] == record_id:
            r["completed"] = completed
            return True
    return False

def delete_record(records: list[dict], record_id: int) -> bool:
    """Удаляет запись по id. True при успехе, False если id не найден."""
    for i, r in enumerate(records):
        if r["id"] == record_id:
            del records[i]
            return True
    return False

def statistics(records: list[dict]) -> dict:
    """Статистика по текущему списку. Исходный список не меняет.

    Ключи: total, completed, not_completed, total_amount, by_category
    (by_category — словарь {категория: сумма}, отсортированный по алфавиту).
    """
    total = len(records)
    completed = sum(1 for r in records if r["completed"])
    by_cat: dict[str, int] = {}
    for r in records:
        cat = r["category"].strip()
        by_cat[cat] = by_cat.get(cat, 0) + r["amount"]
    return {
        "total": total,
        "completed": completed,
        "not_completed": total - completed,
        "total_amount": sum(r["amount"] for r in records),
        "by_category": dict(sorted(by_cat.items())),
    }
