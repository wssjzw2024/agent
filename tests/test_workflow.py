import unittest

from app.workflow import create_task


class CreateTaskTests(unittest.TestCase):
    def test_creates_pending_task(self):
        task = create_task("帮我整理报销材料")

        self.assertEqual(task["question"], "帮我整理报销材料")
        self.assertEqual(task["status"], "pending")
        self.assertEqual(task["step"], "collect_info")

    def test_rejects_empty_question(self):
        with self.assertRaisesRegex(ValueError, "任务问题不能为空"):
            create_task("")


if __name__ == "__main__":
    unittest.main()
