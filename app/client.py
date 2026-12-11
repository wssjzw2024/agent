"""Small client for an OpenAI-compatible Chat Completions endpoint."""

import json
from typing import Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from app.config import Settings


class ModelAPIError(RuntimeError):
    """Raised when the model API cannot return a valid answer."""


class ModelClient:
    """Call a chat completion endpoint and return the assistant text."""

    def __init__(self, settings: Settings, opener: Callable[..., object] = urlopen) -> None:
        self._settings = settings
        self._opener = opener

    def ask(self, prompt: str) -> str:
        # 先检查问题，再组成请求并发送给模型服务。
        prompt = prompt.strip()
        if not prompt:
            raise ValueError("问题不能为空。")

        payload = {
            "model": self._settings.model,
            "messages": [{"role": "user", "content": prompt}],
        }
        # HTTP 请求使用 JSON 格式，密钥通过请求头发送。
        request = Request(
            url=f"{self._settings.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self._settings.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        try:
            # 等待服务响应，并把 JSON 文本转成 Python 字典。
            with self._opener(request, timeout=self._settings.timeout_seconds) as response:
                response_data = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            raise ModelAPIError(f"模型 API 返回 HTTP {exc.code}。") from exc
        except (URLError, TimeoutError) as exc:
            raise ModelAPIError("无法连接模型 API，请检查网络或服务地址。") from exc
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ModelAPIError("模型 API 返回了无法解析的数据。") from exc

        try:
            answer = response_data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ModelAPIError("模型 API 响应缺少有效回答。") from exc

        if not isinstance(answer, str) or not answer.strip():
            raise ModelAPIError("模型 API 返回了空回答。")
        return answer.strip()
