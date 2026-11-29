import tempfile
import unittest
from pathlib import Path

import storage

class TestStorage(unittest.TestCase):
    def test_missing_file_returns_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            self.assertEqual(storage.load_records(path), [])

    def test_roundtrip(self):
        records = [
            {"id": 1, "title": "Кардио", "category": "кардио", "amount": 30, "completed": False},
            {"id": 2, "title": "Силовая", "category": "силовая", "amount": 45, "completed": True},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            storage.save_records(path, records)
            loaded = storage.load_records(path)
            self.assertEqual(loaded, records)

    def test_corrupted_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            path.write_text("{не json", encoding="utf-8")
            with self.assertRaises(ValueError):
                storage.load_records(path)

    def test_wrong_root_type(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            path.write_text('{"id": 1}', encoding="utf-8")
            with self.assertRaises(ValueError):
                storage.load_records(path)

    def test_duplicate_ids_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            path.write_text(
                '[{"id":1,"title":"a","category":"b","amount":1,"completed":false},'
                '{"id":1,"title":"c","category":"d","amount":1,"completed":true}]',
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                storage.load_records(path)

if __name__ == "__main__":
    unittest.main()
