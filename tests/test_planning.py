import unittest
from datetime import datetime
from media_workflow.planning import build_schedule, make_checklist
from media_workflow.exports import rows_to_csv
import csv
from io import StringIO

class PlanningTests(unittest.TestCase):
    def test_checklist_includes_clean_custom_tasks(self):
        tasks = make_checklist("Commercial", ["Confirm brief"], ["  Add release  ", "", "  "])
        self.assertEqual([x["task"] for x in tasks], ["Confirm brief", "Add release"])
        self.assertTrue(all(not x["done"] for x in tasks))

    def test_schedule_is_sequential_and_flags_wrap(self):
        start = datetime(2026, 1, 1, 9)
        result = build_schedule(start, datetime(2026, 1, 1, 10), [{"activity":"A", "minutes":30}, {"activity":"B", "minutes":45}])
        self.assertEqual(result[0]["end"], result[1]["start"])
        self.assertFalse(result[0]["overrun"])
        self.assertTrue(result[1]["overrun"])

    def test_csv_export_escapes_commas_quotes_and_newlines(self):
        content = rows_to_csv(["Project", "Task", "Done"], [('A, "B"', "line one\nline two", True)])
        parsed = list(csv.reader(StringIO(content)))
        self.assertEqual(parsed[1], ['A, "B"', "line one\nline two", "True"])

    def test_schedule_rejects_bad_inputs(self):
        with self.assertRaises(ValueError): build_schedule(datetime(2026,1,1,10), datetime(2026,1,1,9), [])
        with self.assertRaises(ValueError): build_schedule(datetime(2026,1,1,9), datetime(2026,1,1,10), [{"minutes":0}])

if __name__ == "__main__": unittest.main()
