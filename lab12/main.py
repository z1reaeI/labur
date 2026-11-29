import sys
from pathlib import Path

import logic
import storage

DATA_PATH = Path(__file__).parent / "data.json"
UNIT = "мин"          # вариант 4
MENU = """
=== План тренировок ===
1. Показать тренировки
2. Добавить тренировку
3. Найти тренировку
4. Изменить статус
5. Удалить тренировку
6. Показать статистику
7. Сохранить данные
0. Выйти
"""

def input_nonempty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Значение не должно быть пустым. Повторите ввод.")

def input_int(prompt: str, *, min_value: int = 0) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Введите целое число.")
            continue
        if value < min_value:
            print(f"Число должно быть не меньше {min_value}.")
            continue
        return value

def input_yes_no(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("да", "yes", "y", "д"):
            return True
        if answer in ("нет", "no", "n", "н"):
            return False
        print("Ответьте «да» или «нет».")

def show_records(records: list[dict]) -> None:
    if not records:
        print("Нет записей.")
        return
    for r in sorted(records, key=lambda x: x["id"]):
        status = "завершена" if r["completed"] else "не завершена"
        print(f"[{r['id']}] {r['title']} — {r['category']}, "
              f"{r['amount']} {UNIT}, {status}")

def show_statistics(records: list[dict]) -> None:
    st = logic.statistics(records)
    print(f"Всего тренировок: {st['total']}")
    print(f"Завершено: {st['completed']}")
    print(f"Не завершено: {st['not_completed']}")
    print(f"Общая продолжительность ({UNIT}): {st['total_amount']}")
    if st["by_category"]:
        print("По категориям:")
        for cat, total in st["by_category"].items():
            print(f"  {cat}: {total} {UNIT}")
    else:
        print("Категорий нет.")

def save_with_message(records: list[dict]) -> bool:
    try:
        storage.save_records(DATA_PATH, records)
    except OSError as exc:
        print(f"Ошибка сохранения: {exc}")
        return False
    print("Данные сохранены.")
    return True

def run() -> None:
    try:
        records = storage.load_records(DATA_PATH)
    except ValueError as exc:
        print(f"Ошибка загрузки: {exc}")
        print("Запуск прекращён, файл не изменён.")
        sys.exit(1)

    if not DATA_PATH.exists():
        print("Файл data.json не найден. Начинаем с пустого списка.")

    while True:
        print(MENU)
        command = input("Выберите команду: ").strip()

        if command == "1":
            show_records(records)
        elif command == "2":
            title = input_nonempty("Название тренировки: ")
            category = input_nonempty("Категория: ")
            amount = input_int("Продолжительность (мин): ", min_value=0)
            record = logic.add_record(records, title, category, amount)
            print(f"Добавлена тренировка с ID {record['id']}.")
        elif command == "3":
            query = input_nonempty("Подстрока названия: ")
            found = logic.find_records(records, query)
            if not found:
                print("Ничего не найдено.")
            else:
                show_records(found)
        elif command == "4":
            rid = input_int("ID тренировки: ", min_value=1)
            completed = input_yes_no("Отметить как «завершена»? (да/нет): ")
            if logic.set_completed(records, rid, completed):
                print("Статус обновлён.")
            else:
                print(f"Тренировка с ID {rid} не найдена.")
        elif command == "5":
            rid = input_int("ID тренировки: ", min_value=1)
            if input_yes_no(f"Удалить тренировку {rid}? (да/нет): "):
                if logic.delete_record(records, rid):
                    print("Тренировка удалена.")
                else:
                    print(f"Тренировка с ID {rid} не найдена.")
            else:
                print("Удаление отменено.")
        elif command == "6":
            show_statistics(records)
        elif command == "7":
            save_with_message(records)
        elif command == "0":
            if input_yes_no("Сохранить данные перед выходом? (да/нет): "):
                if not save_with_message(records):
                    continue  
            sys.exit(0)
        else:
            print("Неизвестная команда. Повторите ввод.")

if __name__ == "__main__":
    run()
