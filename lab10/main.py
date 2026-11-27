# def read_positive_integer(prompt="Введите целое число больше нуля: "):
#     while True:
#         raw = input(prompt)
#         try:
#             value = int(raw)
#         except ValueError:
#             print("Ошибка: это не целое число.")
#             continue
#         if value <= 0:
#             print("Ошибка: число должно быть больше нуля.")
#             continue
#         return value
# from pathlib import Path
# from files_lab import read_matrix, selected_sum
# from table import row_sums, column_sums
# def read_positive_integer(prompt="Введите целое число больше нуля: "):
#     while True:
#         raw = input(prompt)
#         try:
#             value = int(raw)
#         except ValueError:
#             print("Ошибка: это не целое число.")
#             continue
#         if value <= 0:
#             print("Ошибка: число должно быть больше нуля.")
#             continue
#         return value

from pathlib import Path
from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums
def main():
    folder = Path(__file__).resolve().parent
    source = folder / "matrix.txt"
    report = folder / "report.txt"
    try:
        matrix = read_matrix(source)
    except FileNotFoundError:
        print(f"Ошибка: файл не найден: {source}")
        return
    except UnicodeError:
        print("Ошибка кодировки: файл поврежден или сохранен не в UTF-8")
        return
    except OSError as exc:
        print(f"Ошибка доступа к файлу: {exc}")
        return
    except ValueError as exc:
        print(f"Ошибка формата данных: {exc}")
        return
    rs = row_sums(matrix)
    cs = column_sums(matrix)
    variant_result = selected_sum(matrix)
    lines = [
        "Суммы строк: " + " ".join(map(str, rs)),
        "Суммы столбцов: " + " ".join(map(str, cs)),
        f"Результат варианта: {variant_result}",
    ]
    report_text = "\n".join(lines) + "\n"
    try:
        with open(report, "w", encoding="utf-8") as file:
            file.write(report_text)
    except OSError as exc:
        print(f"Ошибка при записи отчета: {exc}")
        return
    print(f"Успех! Отчет сохранен в: {report}")
if __name__ == "__main__":
    main()
