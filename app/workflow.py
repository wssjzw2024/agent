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


def wait_for_confirmation(task):
    """草稿准备好后，将任务设为等待人工确认。"""
    if task["status"] != "in_progress":
        raise ValueError("只有进行中的任务才能等待确认。")

    if task["step"] != "prepare_draft":
        raise ValueError("只有草稿准备步骤才能进入确认。")

    task["status"] = "waiting_confirmation"
    task["step"] = "confirm_draft"

    return task


def confirm_task(task):
    """人工确认草稿后，完成任务。"""
    if task["status"] != "waiting_confirmation":
        raise ValueError("只有等待人工确认的任务才能确认。")

    if task["step"] != "confirm_draft":
        raise ValueError("只有确认草稿步骤才能完成任务。")

    task["status"] = "completed"
    task["step"] = "done"

    return task


def reject_task(task):
    """人工拒绝草稿后，返回草稿准备步骤。"""
    if task["status"] != "waiting_confirmation":
        raise ValueError("只有等待人工确认的任务才能拒绝。")

    if task["step"] != "confirm_draft":
        raise ValueError("只有确认草稿步骤才能拒绝。")

    task["status"] = "in_progress"
    task["step"] = "prepare_draft"

    return task


def cancel_task(task):
    """取消一个尚未完成的任务。"""
    if task["status"] == "completed":
        raise ValueError("已完成的任务不能取消。")

    if task["status"] == "cancelled":
        raise ValueError("任务已经取消。")

    task["status"] = "cancelled"
    task["step"] = "cancelled"

    return task
