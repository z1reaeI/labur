from pathlib import Path
def read_matrix(path):
    path = Path(path)
    with open(path, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()
    if not lines:
        raise ValueError("Файл пуст: отсутствует заголовок")
    header = lines[0].split()
    if len(header) != 2:
        raise ValueError(
            f"Строка 1: заголовок должен содержать 2 числа, получено {len(header)}"
        )
    try:
        rows, cols = int(header[0]), int(header[1])
    except ValueError:
        raise ValueError(
            f"Строка 1: заголовок должен содержать целые числа: {lines[0]!r}"
        )

    if rows <= 0 or cols <= 0:
        raise ValueError(
            f"Строка 1: размеры должны быть положительными, получено {rows} {cols}"
        )

    data_lines = lines[1:]
    if len(data_lines) != rows:
        raise ValueError(
            f"Ожидалось строк данных: {rows}, получено: {len(data_lines)}"
        )

    matrix = []
    for i, line in enumerate(data_lines, start=2):
        parts = line.split()
        if len(parts) != cols:
            raise ValueError(
                f"Строка {i}: ожидалось {cols} чисел, получено {len(parts)}: {line!r}"
            )
        row = []
        for token in parts:
            try:
                row.append(int(token))
            except ValueError:
                raise ValueError(f"Строка {i}: не целое число {token!r}")
        matrix.append(row)
    return matrix
def selected_sum(matrix):
    if not matrix or not matrix[0]:
        return 0
    return sum(row[0] for row in matrix)
