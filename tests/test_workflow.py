import unittest

from app.workflow import (
    advance_task,
    cancel_task,
    confirm_task,
    create_task,
    reject_task,
    wait_for_confirmation,
)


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

    def test_waits_for_confirmation_after_preparing_draft(self):
        task = create_task("帮我整理报销材料")
        advance_task(task)

        wait_for_confirmation(task)

        self.assertEqual(task["status"], "waiting_confirmation")
        self.assertEqual(task["step"], "confirm_draft")

    def test_rejects_confirmation_when_task_is_not_in_progress(self):
        task = create_task("帮我整理报销材料")

        with self.assertRaisesRegex(ValueError, "只有进行中的任务"):
            wait_for_confirmation(task)

    def test_rejects_confirmation_from_wrong_step(self):
        task = create_task("帮我整理报销材料")
        task["status"] = "in_progress"
        task["step"] = "collect_info"

        with self.assertRaisesRegex(ValueError, "只有草稿准备步骤"):
            wait_for_confirmation(task)

    def test_completes_task_after_confirmation(self):
        task = create_task("帮我整理报销材料")
        advance_task(task)
        wait_for_confirmation(task)

        confirm_task(task)

        self.assertEqual(task["status"], "completed")
        self.assertEqual(task["step"], "done")

    def test_returns_to_draft_after_rejection(self):
        task = create_task("帮我整理报销材料")
        advance_task(task)
        wait_for_confirmation(task)

        reject_task(task)

        self.assertEqual(task["status"], "in_progress")
        self.assertEqual(task["step"], "prepare_draft")

    def test_rejects_confirmation_when_not_waiting(self):
        task = create_task("帮我整理报销材料")

        with self.assertRaisesRegex(ValueError, "只有等待人工确认的任务"):
            confirm_task(task)

    def test_rejects_rejection_when_not_waiting(self):
        task = create_task("帮我整理报销材料")

        with self.assertRaisesRegex(ValueError, "只有等待人工确认的任务"):
            reject_task(task)

    def test_cancels_pending_task(self):
        task = create_task("帮我整理报销材料")

        cancel_task(task)

        self.assertEqual(task["status"], "cancelled")
        self.assertEqual(task["step"], "cancelled")

    def test_cancels_task_waiting_for_confirmation(self):
        task = create_task("帮我整理报销材料")
        advance_task(task)
        wait_for_confirmation(task)

        cancel_task(task)

        self.assertEqual(task["status"], "cancelled")
        self.assertEqual(task["step"], "cancelled")

    def test_rejects_cancelling_completed_task(self):
        task = create_task("帮我整理报销材料")
        advance_task(task)
        wait_for_confirmation(task)
        confirm_task(task)

        with self.assertRaisesRegex(ValueError, "已完成的任务不能取消"):
            cancel_task(task)

    def test_rejects_cancelling_task_twice(self):
        task = create_task("帮我整理报销材料")
        cancel_task(task)

        with self.assertRaisesRegex(ValueError, "任务已经取消"):
            cancel_task(task)


if __name__ == "__main__":
    unittest.main()
