import unittest

from app.workflow import advance_task, create_task


class CreateTaskTests(unittest.TestCase):
    def test_creates_pending_task(self):
        task = create_task("帮我整理报销材料")

        self.assertEqual(task["question"], "帮我整理报销材料")
        self.assertEqual(task["status"], "pending")
        self.assertEqual(task["step"], "collect_info")

    def test_rejects_empty_question(self):
        with self.assertRaisesRegex(ValueError, "任务问题不能为空"):
            create_task("")

    def test_advances_task_to_prepare_draft(self):
        task = create_task("帮我整理报销材料")

        advance_task(task)

        self.assertEqual(task["status"], "in_progress")
        self.assertEqual(task["step"], "prepare_draft")

    def test_rejects_advancing_task_that_is_not_pending(self):
        task = create_task("帮我整理报销材料")
        task["status"] = "in_progress"

        with self.assertRaisesRegex(ValueError, "只有等待处理的任务才能开始"):
            advance_task(task)


if __name__ == "__main__":
    unittest.main()
