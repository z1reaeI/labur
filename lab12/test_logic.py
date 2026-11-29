import unittest

import logic

def sample():
    return [
        {"id": 1, "title": "Кардио", "category": "кардио", "amount": 30, "completed": False},
        {"id": 2, "title": "Силовая", "category": "силовая", "amount": 45, "completed": True},
        {"id": 3, "title": "Растяжка", "category": "кардио", "amount": 15, "completed": False},
    ]

class TestLogic(unittest.TestCase):
    def test_empty_statistics(self):
        st = logic.statistics([])
        self.assertEqual(st["total"], 0)
        self.assertEqual(st["completed"], 0)
        self.assertEqual(st["not_completed"], 0)
        self.assertEqual(st["total_amount"], 0)
        self.assertEqual(st["by_category"], {})

    def test_add_trims_and_status_false(self):
        records = []
        rec = logic.add_record(records, "  Кардио  ", "  кардио  ", 30)
        self.assertEqual(rec["title"], "Кардио")
        self.assertEqual(rec["category"], "кардио")
        self.assertFalse(rec["completed"])
        self.assertEqual(rec["id"], 1)

    def test_duplicate_titles_different_ids(self):
        records = []
        a = logic.add_record(records, "Кардио", "кардио", 30)
        b = logic.add_record(records, "Кардио", "кардио", 40)
        self.assertNotEqual(a["id"], b["id"])

    def test_search_case_insensitive(self):
        records = sample()
        self.assertEqual(len(logic.find_records(records, "кар")), 2)
        self.assertEqual(len(logic.find_records(records, "СИЛ")), 1)

    def test_search_empty_query_rejected(self):
        with self.assertRaises(ValueError):
            logic.find_records(sample(), "   ")

    def test_set_completed_unknown(self):
        records = sample()
        self.assertFalse(logic.set_completed(records, 999, True))

    def test_delete_keeps_ids(self):
        records = sample()
        self.assertTrue(logic.delete_record(records, 1))
        self.assertEqual([r["id"] for r in records], [2, 3])
        new = logic.add_record(records, "Новая", "кардио", 20)
        self.assertEqual(new["id"], 4)

    def test_statistics_two_categories(self):
        st = logic.statistics(sample())
        self.assertEqual(st["total"], 3)
        self.assertEqual(st["completed"], 1)
        self.assertEqual(st["not_completed"], 2)
        self.assertEqual(st["total_amount"], 90)
        self.assertEqual(st["by_category"], {"кардио": 45, "силовая": 45})

    def test_validate_strict_types(self):
        bad = [
            [{"id": True, "title": "a", "category": "b", "amount": 1, "completed": False}],
            [{"id": 1, "title": " ", "category": "b", "amount": 1, "completed": False}],
            [{"id": 1, "title": "a", "category": "b", "amount": True, "completed": False}],
            [{"id": 1, "title": "a", "category": "b", "amount": 1, "completed": 1}],
        ]
        for data in bad:
            with self.assertRaises(ValueError):
                logic.validate_records(data)

    def test_validate_duplicate_ids(self):
        data = [
            {"id": 1, "title": "a", "category": "b", "amount": 1, "completed": False},
            {"id": 1, "title": "c", "category": "d", "amount": 1, "completed": True},
        ]
        with self.assertRaises(ValueError):
            logic.validate_records(data)

if __name__ == "__main__":
    unittest.main()
