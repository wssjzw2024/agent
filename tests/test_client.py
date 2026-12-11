import json

import pytest

from app.client import ModelAPIError, ModelClient
from app.config import Settings


class FakeResponse:
    def __init__(self, payload: dict) -> None:
        self._payload = payload

    def __enter__(self) -> "FakeResponse":
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def read(self) -> bytes:
        return json.dumps(self._payload).encode("utf-8")


def make_settings() -> Settings:
    return Settings(
        api_key="test-key",
        model="test-model",
        base_url="https://example.test/v1",
        timeout_seconds=5,
    )


def test_client_returns_answer_from_api_response() -> None:
    captured: dict[str, object] = {}

    def opener(request: object, timeout: float) -> FakeResponse:
        captured["request"] = request
        captured["timeout"] = timeout
        return FakeResponse(
            {"choices": [{"message": {"content": "测试回答"}}]}
        )

    answer = ModelClient(make_settings(), opener=opener).ask("  测试问题  ")

    assert answer == "测试回答"
    request = captured["request"]
    assert request.full_url == "https://example.test/v1/chat/completions"
    assert request.get_header("Authorization") == "Bearer test-key"
    assert captured["timeout"] == 5


def test_client_rejects_empty_prompt() -> None:
    client = ModelClient(make_settings(), opener=lambda *_args, **_kwargs: None)

    with pytest.raises(ValueError, match="问题不能为空"):
        client.ask("   ")


def test_client_rejects_invalid_response() -> None:
    client = ModelClient(
        make_settings(), opener=lambda *_args, **_kwargs: FakeResponse({})
    )

    with pytest.raises(ModelAPIError, match="缺少有效回答"):
        client.ask("测试问题")
