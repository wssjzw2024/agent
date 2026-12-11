"""启动命令行问答程序。"""

from app.client import ModelAPIError, ask_model


def main():
    question = input("请输入问题：").strip()

    if not question:
        print("问题不能为空。")
        return

    try:
        answer = ask_model(question)
    except ValueError as error:
        print(f"配置错误：{error}")
    except ModelAPIError as error:
        print(f"请求失败：{error}")
    else:
        print(f"模型回答：{answer}")


if __name__ == "__main__":
    main()
