import os
import tempfile
import unittest

from storage import load_tasks, save_tasks
from tasks import add_task, complete_task, delete_task, filter_tasks


class PlannerTest(unittest.TestCase):
    def setUp(self):
        self.tasks = []
        add_task(self.tasks, "Отчёт", "2026-12-20", "low")
        add_task(self.tasks, "Экзамен", "2026-12-15", "high")
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "data.json")

    def test_add(self):
        self.assertEqual(add_task(self.tasks, " Тест ", "2026-12-31", "low")["id"], 3)

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            add_task(self.tasks, "   ", "2026-12-31", "low")

    def test_leap_day_boundary(self):
        add_task(self.tasks, "A", "2028-02-29", "low")
        with self.assertRaises(ValueError):
            add_task(self.tasks, "B", "2027-02-29", "low")

    def test_complete_twice(self):
        complete_task(self.tasks, 1)
        with self.assertRaises(ValueError):
            complete_task(self.tasks, 1)

    def test_delete_missing(self):
        delete_task(self.tasks, 1)
        with self.assertRaises(ValueError):
            delete_task(self.tasks, 1)

    def test_filter_and_sort(self):
        self.assertEqual([t["id"] for t in filter_tasks(self.tasks)], [2, 1])
        self.assertEqual(len(filter_tasks(self.tasks, "high", False)), 1)

    def test_save_load(self):
        save_tasks(self.tasks, self.path)
        self.assertEqual(load_tasks(self.path), self.tasks)

    def test_missing_file(self):
        self.assertEqual(load_tasks(self.path), [])

    def test_duplicate_ids(self):
        save_tasks([self.tasks[0], self.tasks[0]], self.path)
        with self.assertRaises(ValueError):
            load_tasks(self.path)
