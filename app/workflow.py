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
