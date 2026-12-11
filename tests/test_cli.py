import unittest
from unittest.mock import patch

from app.cli import main
from app.client import ModelAPIError


class MainTests(unittest.TestCase):
    def test_prints_model_answer(self):
        with patch("builtins.input", return_value="你好"):
            with patch("app.cli.ask_model", return_value="你好！") as ask_model:
                with patch("builtins.print") as print_output:
                    main()

        ask_model.assert_called_once_with("你好")
        print_output.assert_called_once_with("模型回答：你好！")

    def test_does_not_call_model_for_empty_question(self):
        with patch("builtins.input", return_value="   "):
            with patch("app.cli.ask_model") as ask_model:
                with patch("builtins.print") as print_output:
                    main()

        ask_model.assert_not_called()
        print_output.assert_called_once_with("问题不能为空。")

    def test_prints_request_error(self):
        with patch("builtins.input", return_value="你好"):
            with patch(
                "app.cli.ask_model",
                side_effect=ModelAPIError("网络连接失败"),
            ):
                with patch("builtins.print") as print_output:
                    main()

        print_output.assert_called_once_with("请求失败：网络连接失败")


if __name__ == "__main__":
    unittest.main()
