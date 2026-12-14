import json
import os
import unittest
from unittest.mock import patch

from app.client import ModelAPIError, ask_model


class FakeResponse:
    def __init__(self, data):
        self.data = data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return None

    def read(self):
        return json.dumps(self.data).encode("utf-8")


class AskModelTests(unittest.TestCase):
    def test_returns_answer_from_api_response(self):
        response = FakeResponse(
            {"choices": [{"message": {"content": "测试回答"}}]}
        )
        environment = {
            "DEEPSEEK_API_KEY": "test-key",
            "DEEPSEEK_API_URL": "https://relay.example.com/v1/chat/completions",
            "DEEPSEEK_MODEL": "test-model",
        }

        with patch.dict(os.environ, environment):
            with patch("app.client.urlopen", return_value=response) as mock_urlopen:
                answer = ask_model("你好")

        self.assertEqual(answer, "测试回答")
        request = mock_urlopen.call_args.args[0]
        self.assertEqual(
            request.full_url,
            "https://relay.example.com/v1/chat/completions",
        )
        self.assertEqual(request.get_header("Authorization"), "Bearer test-key")
        sent_data = json.loads(request.data.decode("utf-8"))
        self.assertEqual(sent_data["model"], "test-model")
        self.assertEqual(sent_data["messages"][0]["content"], "你好")

    def test_reports_missing_answer_in_api_response(self):
        response = FakeResponse({})
        environment = {
            "DEEPSEEK_API_KEY": "test-key",
            "DEEPSEEK_MODEL": "test-model",
        }

        with patch.dict(os.environ, environment):
            with patch("app.client.urlopen", return_value=response):
                with self.assertRaisesRegex(ModelAPIError, "没有回答"):
                    ask_model("你好")


if __name__ == "__main__":
    unittest.main()
