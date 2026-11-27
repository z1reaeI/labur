import json
import tempfile
import unittest
from pathlib import Path
from analysis import validate_todos, completion_counts, top_users, select_tasks
SAMPLE = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]
class AnalysisTests(unittest.TestCase):
    def test_sample_counts_leaders_and_saved_selection(self):
        validate_todos(SAMPLE)
        counts = completion_counts(SAMPLE)
        self.assertEqual(counts, {5: 2, 10: 2})
        self.assertEqual(top_users(counts), [5, 10])
        result = [todo for todo in SAMPLE if todo["userId"] in top_users(counts) and todo["completed"]]
        self.assertEqual([todo["id"] for todo in result], [1, 3, 4, 5])

    def test_empty_and_no_completed(self):
        self.assertEqual(top_users(completion_counts([])), [])
        no_completed = [dict(todo, completed=False) for todo in SAMPLE]
        self.assertEqual(top_users(completion_counts(no_completed)), [])
        self.assertEqual([todo for todo in no_completed if todo["completed"]], [])

    def test_single_and_tied_leaders(self):
        self.assertEqual(top_users({7: 3, 8: 1}), [7])
        self.assertEqual(top_users({7: 2, 8: 2, 9: 1}), [7, 8])

    def test_variant_10(self):
        result = select_tasks(SAMPLE, 5, 5)
        self.assertEqual([todo["id"] for todo in result], [2, 5])
        self.assertEqual(select_tasks(SAMPLE, 999, 5), [])
        self.assertEqual(select_tasks(SAMPLE, 5, 20), [])
        self.assertEqual([todo["id"] for todo in select_tasks(SAMPLE, 5, 6)], [5])

    def test_validation_errors(self):
        invalid_sets = [
            {},
            [dict(SAMPLE[0]), dict(SAMPLE[0])],
            [{ "id": 1, "title": "Тест", "completed": True }],
            [dict(SAMPLE[0], completed="false")],
            [dict(SAMPLE[0], id=True)],
        ]
        for data in invalid_sets:
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    validate_todos(data)

    def test_json_round_trip(self):
        selected = select_tasks(SAMPLE, 5, 5)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "selected.json"
            with open(path, "w", encoding="utf-8") as file:
                json.dump(selected, file, ensure_ascii=False, indent=2)
            with open(path, "r", encoding="utf-8") as file:
                restored = json.load(file)
        self.assertEqual(restored, selected)


if __name__ == "__main__":
    unittest.main()
