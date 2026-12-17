"""最小工作流状态示例。"""


def create_task(question):
    """创建一个新的任务状态。"""
    question = question.strip()

    if not question:
        raise ValueError("任务问题不能为空。")

    task = {
        "question": question,
        "status": "pending",
        "step": "collect_info",
    }

    return task


def advance_task(task):
    """把等待处理的任务推进到准备草稿步骤。"""
    if task["status"] != "pending":
        raise ValueError("只有等待处理的任务才能开始。")

    task["status"] = "in_progress"
    task["step"] = "prepare_draft"

    return task
