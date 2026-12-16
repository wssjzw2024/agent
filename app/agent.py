"""使用模型按需查询本地员工知识库。"""

import json
import logging

from app.config import get_api_key, get_model
from app.client import ModelAPIError
from app.tools import search_knowledge


logger = logging.getLogger(__name__)


TOOL_DEFINITION = {
    "type": "function",
    "function": {
        "name": "search_knowledge",
        "description": "查询员工知识库中的办公时间、报销流程或密码重置说明。",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "用户想查询的问题或关键词。",
                }
            },
            "required": ["query"],
            "additionalProperties": False,
        },
    },
}


def ask_agent(question):
    """让模型按需调用只读知识查询工具，并根据结果回答。"""
    question = question.strip()
    if not question:
        raise ValueError("问题不能为空。")

    logger.info("Agent 开始处理请求")

    try:
        from openai import APIError, OpenAI
    except ImportError as error:
        raise ModelAPIError(
            "尚未安装 OpenAI SDK，请运行 python -m pip install -e .。"
        ) from error

    client = OpenAI(
        api_key=get_api_key(),
        base_url="https://api.deepseek.com",
    )
    messages = [
        {
            "role": "system",
            "content": (
                "你是员工常见问题助手。需要知识库信息时调用查询工具。"
                "回答必须依据工具返回的内容。工具没有相关信息时，明确说明暂时查不到。"
            ),
        },
        {"role": "user", "content": question},
    ]

    try:
        response = client.chat.completions.create(
            model=get_model(),
            messages=messages,
            tools=[TOOL_DEFINITION],
            tool_choice="auto",
        )
        assistant_message = response.choices[0].message
    except APIError as error:
        raise ModelAPIError("SDK 请求模型服务失败。") from error
    except (AttributeError, IndexError, TypeError) as error:
        raise ModelAPIError("模型服务的响应无法读取。") from error

    tool_calls = assistant_message.tool_calls
    if not tool_calls:
        answer = _get_answer(assistant_message.content)
        logger.info("Agent 直接回答完成")
        return answer

    messages.append(assistant_message)
    for tool_call in tool_calls:
        logger.info("模型请求工具 %s", tool_call.function.name)
        result = _run_tool_call(tool_call)
        logger.info("工具查询完成，found=%s", result["found"])
        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, ensure_ascii=False),
            }
        )

    try:
        response = client.chat.completions.create(
            model=get_model(),
            messages=messages,
        )
        final_message = response.choices[0].message
    except APIError as error:
        raise ModelAPIError("模型根据查询结果生成回答时失败。") from error
    except (AttributeError, IndexError, TypeError) as error:
        raise ModelAPIError("模型服务的响应无法读取。") from error

    if final_message.tool_calls:
        raise ModelAPIError("模型重复请求工具，暂时无法完成回答。")

    answer = _get_answer(final_message.content)
    logger.info("Agent 回答生成完成")
    return answer


def _run_tool_call(tool_call):
    """检查模型给出的工具名称和 JSON 参数，再运行本地工具。"""
    if tool_call.function.name != "search_knowledge":
        raise ModelAPIError("模型请求了未注册的工具。")

    try:
        arguments = json.loads(tool_call.function.arguments)
    except (json.JSONDecodeError, TypeError) as error:
        raise ModelAPIError("模型给出的工具参数不是有效 JSON。") from error

    if not isinstance(arguments, dict) or set(arguments) != {"query"}:
        raise ModelAPIError("查询工具参数必须只包含 query 字段。")

    try:
        answer = search_knowledge(arguments["query"])
    except (TypeError, ValueError) as error:
        raise ModelAPIError(f"查询工具参数无效：{error}") from error

    if answer is None:
        return {"found": False, "answer": None}

    return {"found": True, "answer": answer}


def _get_answer(content):
    if not isinstance(content, str) or not content.strip():
        raise ModelAPIError("模型服务返回了空回答。")

    return content.strip()


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s %(name)s %(message)s",
    )

    question = input("请输入员工问题：").strip()
    if not question:
        print("问题不能为空。")
        return

    try:
        answer = ask_agent(question)
    except ValueError as error:
        print(f"输入错误：{error}")
    except ModelAPIError as error:
        logger.error("Agent 请求失败：%s", error)
        print(f"请求失败：{error}")
    else:
        print(f"回答：{answer}")


if __name__ == "__main__":
    main()
