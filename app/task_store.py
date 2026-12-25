"""保存和读取工作流任务。"""

import json
from pathlib import Path


def save_task(task, file_path):
    """把任务保存到 JSON 文件。"""
    path = Path(file_path)

    with path.open("w", encoding="utf-8") as file:
        json.dump(task, file, ensure_ascii=False, indent=2)


def load_task(file_path):
    """从 JSON 文件读取并检查任务。"""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("任务文件不存在。")

    try:
        with path.open("r", encoding="utf-8") as file:
            task = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError("任务文件不是有效的 JSON。") from error

    if not isinstance(task, dict):
        raise ValueError("任务文件内容必须是 JSON 对象。")

    required_fields = ("question", "status", "step")

    for field in required_fields:
        if field not in task:
            raise ValueError(f"任务文件缺少字段：{field}。")

        if not isinstance(task[field], str):
            raise ValueError(f"任务字段 {field} 必须是字符串。")

    return task
