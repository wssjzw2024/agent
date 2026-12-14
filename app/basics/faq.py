"""Python 小练习：从本地问答字典里查找回答。"""

answers = {
    "你好": "你好，很高兴认识你！",
    "你能做什么": "我可以回答预先写好的问题。",
}


def get_answer(question):
    return answers.get(question, "我还不知道这个问题的答案。")


def main():
    question = input("请输入问题：")
    answer = get_answer(question)
    print(answer)


if __name__ == "__main__":
    main()
