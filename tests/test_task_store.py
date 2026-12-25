import tempfile
import unittest
from pathlib import Path

from app.task_store import load_task, save_task
from app.workflow import (
    advance_task,
    confirm_task,
    create_task,
    wait_for_confirmation,
)


class TaskStoreTests(unittest.TestCase):
    def test_saves_and_loads_task(self):
        task = create_task("帮我整理报销材料")
        advance_task(task)
        wait_for_confirmation(task)

        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "task.json"

            save_task(task, file_path)
            loaded_task = load_task(file_path)

        self.assertEqual(loaded_task["question"], "帮我整理报销材料")
        self.assertEqual(loaded_task["status"], "waiting_confirmation")
        self.assertEqual(loaded_task["step"], "confirm_draft")

    def test_rejects_missing_task_file(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "missing.json"

            with self.assertRaisesRegex(FileNotFoundError, "任务文件不存在"):
                load_task(file_path)

    def test_rejects_invalid_json(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "task.json"
            file_path.write_text("这不是 JSON", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "任务文件不是有效的 JSON"):
                load_task(file_path)

    def test_rejects_json_list(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "task.json"
            file_path.write_text('["not", "a", "task"]', encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "必须是 JSON 对象"):
                load_task(file_path)

    def test_rejects_missing_task_field(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "task.json"
            file_path.write_text(
                '{"question": "整理报销材料", "status": "pending"}',
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "缺少字段：step"):
                load_task(file_path)

    def test_rejects_task_field_with_wrong_type(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "task.json"
            file_path.write_text(
                '{"question": "整理报销材料", "status": "pending", "step": 1}',
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "step 必须是字符串"):
                load_task(file_path)

    def test_loaded_task_can_continue_workflow(self):
        task = create_task("帮我整理报销材料")
        advance_task(task)
        wait_for_confirmation(task)

        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "task.json"

            save_task(task, file_path)
            loaded_task = load_task(file_path)

        confirm_task(loaded_task)

        self.assertEqual(loaded_task["status"], "completed")
        self.assertEqual(loaded_task["step"], "done")


if __name__ == "__main__":
    unittest.main()
