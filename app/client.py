"""通过 DeepSeek Chat Completions API 发送一个问题。"""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from app.config import get_api_key, get_model


class ModelAPIError(RuntimeError):
    """模型服务请求失败时使用的错误。"""


def ask_model(question):
    question = question.strip()
    if not question:
        raise ValueError("问题不能为空。")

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
