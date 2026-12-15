"""通过 DeepSeek Chat Completions API 发送一个问题。"""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from app.config import get_api_key, get_client_mode, get_model


class ModelAPIError(RuntimeError):
    """模型服务请求失败时使用的错误。"""


def ask_model(question):
    question = question.strip()
    if not question:
        raise ValueError("问题不能为空。")

    if get_client_mode() == "sdk":
        return ask_model_with_sdk(question)

    payload = {
        "model": get_model(),
        "messages": [{"role": "user", "content": question}],
    }
    request = Request(
        "https://api.deepseek.com/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {get_api_key()}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=30) as response:
            response_data = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        raise ModelAPIError(f"模型服务返回 HTTP {error.code}。") from error
    except (URLError, TimeoutError) as error:
        raise ModelAPIError("无法连接模型服务，请检查网络。") from error
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ModelAPIError("模型服务返回的数据无法读取。") from error

    try:
        answer = response_data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as error:
        raise ModelAPIError("模型服务的响应中没有回答。") from error

    if not isinstance(answer, str) or not answer.strip():
        raise ModelAPIError("模型服务返回了空回答。")

    return answer.strip()


def ask_model_with_sdk(question):
    """使用 OpenAI Python SDK 调用 DeepSeek 兼容接口。"""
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

    try:
        response = client.chat.completions.create(
            model=get_model(),
            messages=[{"role": "user", "content": question}],
        )
        answer = response.choices[0].message.content
    except APIError as error:
        raise ModelAPIError("SDK 请求模型服务失败。") from error
    except (AttributeError, IndexError, TypeError) as error:
        raise ModelAPIError("模型服务的响应中没有回答。") from error

    if not isinstance(answer, str) or not answer.strip():
        raise ModelAPIError("模型服务返回了空回答。")

    return answer.strip()
