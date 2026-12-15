"""用于查询模拟员工知识库的只读工具。"""


KNOWLEDGE = {
    "办公时间": "工作日办公时间是上午 9 点到下午 6 点。",
    "报销流程": "提交报销申请时，需要附上发票并填写报销表。",
    "密码重置": "请联系管理员重置工作账号密码。",
}


def search_knowledge(query):
    """按问题关键词查询知识库，找不到时返回 None。"""
    if not isinstance(query, str):
        raise TypeError("查询内容必须是文字。")

    query = query.strip()
    if not query:
        raise ValueError("查询内容不能为空。")

    for keyword, answer in KNOWLEDGE.items():
        if keyword in query:
            return answer

    return None


if __name__ == "__main__":
    question = input("请输入要查询的员工问题：")
    answer = search_knowledge(question)

    if answer is None:
        print("知识库中没有这条信息。")
    else:
        print(f"查询结果：{answer}")
