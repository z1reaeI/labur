import json
from pathlib import Path

from logic import validate_records

def load_records(path: str | Path) -> list[dict]:
    """Загружает и валидирует data.json.

    Если файла нет — возвращает [].
    При повреждении/неверной кодировке/структуре бросает ValueError с причиной.
    """
    p = Path(path)
    if not p.exists():
        return []
    try:
        text = p.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Файл не в кодировке UTF-8: {exc}") from exc
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Повреждённый JSON: {exc}") from exc
    validate_records(data)
    return data

def save_records(path: str | Path, records: list[dict]) -> None:
    """Сохраняет записи в UTF-8. Бросает OSError при ошибке записи."""
    p = Path(path)
    text = json.dumps(records, ensure_ascii=False, indent=2)
    p.write_text(text, encoding="utf-8")
