import json
import os
import sys
import types
import unittest
from unittest.mock import Mock, patch

from app.agent import ask_agent
from app.client import ModelAPIError


def make_fake_openai(*responses):
    """创建返回指定模拟结果的 OpenAI 模块。"""
    completions = types.SimpleNamespace(create=Mock(side_effect=responses))
    fake_client = types.SimpleNamespace(
        chat=types.SimpleNamespace(completions=completions)
    )
    fake_openai = types.ModuleType("openai")
    fake_openai.APIError = type("APIError", (Exception,), {})
    fake_openai.OpenAI = Mock(return_value=fake_client)
    return fake_openai, completions


class AskAgentTests(unittest.TestCase):
    def test_rejects_empty_direct_answer(self):
        assistant_message = types.SimpleNamespace(
            content="",
            tool_calls=None,
        )
        fake_openai, _ = make_fake_openai(
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=assistant_message)]
            )
        )

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                with self.assertRaisesRegex(
                    ModelAPIError,
                    "模型服务返回了空回答",
                ):
                    ask_agent("你好")
    def test_logs_when_agent_answers_without_tool(self):
        assistant_message = types.SimpleNamespace(
            content="办公时间是上午九点到下午六点。",
            tool_calls=None,
        )
        fake_openai, completions = make_fake_openai(
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=assistant_message)]
            )
        )

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                with self.assertLogs("app.agent", level="INFO") as logs:
                    answer = ask_agent("你好")

        self.assertEqual(answer, "办公时间是上午九点到下午六点。")
        self.assertEqual(completions.create.call_count, 1)
        self.assertIn("Agent 直接回答完成", "\n".join(logs.output))

    def test_logs_tool_call_and_result(self):
        tool_call = types.SimpleNamespace(
            id="call-1",
            function=types.SimpleNamespace(
                name="search_knowledge",
                arguments='{"query": "报销流程"}',
            ),
        )
        assistant_message = types.SimpleNamespace(
            content=None,
            tool_calls=[tool_call],
        )
        final_message = types.SimpleNamespace(
            content="报销需要准备发票。",
            tool_calls=None,
        )
        fake_openai, _ = make_fake_openai(
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=assistant_message)]
            ),
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=final_message)]
            ),
        )

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                with self.assertLogs("app.agent", level="INFO") as logs:
                    ask_agent("报销要准备什么？")

        log_text = "\n".join(logs.output)
        self.assertIn("Agent 开始处理请求", log_text)
        self.assertIn("模型请求工具 search_knowledge", log_text)
        self.assertIn("工具查询完成，found=True", log_text)
        self.assertIn("Agent 回答生成完成", log_text)

    def test_uses_tool_result_to_answer_question(self):
        tool_call = types.SimpleNamespace(
            id="call-1",
            function=types.SimpleNamespace(
                name="search_knowledge",
                arguments='{"query": "报销流程"}',
            ),
        )
        assistant_message = types.SimpleNamespace(
            content=None,
            tool_calls=[tool_call],
        )
        final_message = types.SimpleNamespace(
            content="报销需要附上发票并填写报销表。",
            tool_calls=None,
        )
        fake_openai, completions = make_fake_openai(
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=assistant_message)]
            ),
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=final_message)]
            ),
        )

        with patch.dict(
            os.environ,
            {"DEEPSEEK_API_KEY": "test-key", "DEEPSEEK_MODEL": "test-model"},
        ):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                answer = ask_agent("报销要准备什么？")

        self.assertEqual(answer, "报销需要附上发票并填写报销表。")
        self.assertEqual(completions.create.call_count, 2)
        second_request = completions.create.call_args_list[1].kwargs
        self.assertEqual(second_request["messages"][-1]["role"], "tool")
        self.assertEqual(second_request["messages"][-1]["tool_call_id"], "call-1")
        tool_result = json.loads(second_request["messages"][-1]["content"])
        self.assertEqual(tool_result["found"], True)

    def test_rejects_invalid_tool_arguments(self):
        tool_call = types.SimpleNamespace(
            id="call-1",
            function=types.SimpleNamespace(
                name="search_knowledge",
                arguments='{"query": "报销流程", "extra": true}',
            ),
        )
        assistant_message = types.SimpleNamespace(
            content=None,
            tool_calls=[tool_call],
        )
        fake_openai, _ = make_fake_openai(
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=assistant_message)]
            )
        )

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                with self.assertRaisesRegex(ModelAPIError, "只包含 query"):
                    ask_agent("报销要准备什么？")

    def test_rejects_invalid_json_tool_arguments(self):
        tool_call = types.SimpleNamespace(
            id="call-1",
            function=types.SimpleNamespace(
                name="search_knowledge",
                arguments='{"query": ',
            ),
        )
        assistant_message = types.SimpleNamespace(
            content=None,
            tool_calls=[tool_call],
        )
        fake_openai, _ = make_fake_openai(
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=assistant_message)]
            )
        )

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                with self.assertRaisesRegex(
                    ModelAPIError,
                    "工具参数不是有效 JSON",
                ):
                    ask_agent("报销要准备什么？")

    def test_rejects_unregistered_tool(self):
        tool_call = types.SimpleNamespace(
            id="call-unknown",
            function=types.SimpleNamespace(
                name="unknown_tool",
                arguments="{}",
            ),
        )
        assistant_message = types.SimpleNamespace(
            content=None,
            tool_calls=[tool_call],
        )
        fake_openai, _ = make_fake_openai(
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=assistant_message)]
            )
        )

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                with self.assertRaisesRegex(
                    ModelAPIError,
                    "未注册的工具",
                ):
                    ask_agent("报销要准备什么？")

    def test_passes_not_found_result_back_to_model(self):
        tool_call = types.SimpleNamespace(
            id="call-2",
            function=types.SimpleNamespace(
                name="search_knowledge",
                arguments='{"query": "附近餐厅"}',
            ),
        )
        assistant_message = types.SimpleNamespace(
            content=None,
            tool_calls=[tool_call],
        )
        final_message = types.SimpleNamespace(
            content="知识库里暂时没有附近餐厅的信息。",
            tool_calls=None,
        )
        fake_openai, completions = make_fake_openai(
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=assistant_message)]
            ),
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=final_message)]
            ),
        )

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                answer = ask_agent("附近有什么餐厅？")

        self.assertEqual(answer, "知识库里暂时没有附近餐厅的信息。")
        second_request = completions.create.call_args_list[1].kwargs
        tool_result = json.loads(second_request["messages"][-1]["content"])
        self.assertEqual(tool_result, {"found": False, "answer": None})

    def test_converts_sdk_api_error_to_model_api_error(self):
        sdk_api_error = type("APIError", (Exception,), {})
        fake_openai, _ = make_fake_openai(
            sdk_api_error("simulated API failure")
        )
        fake_openai.APIError = sdk_api_error

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                with self.assertRaisesRegex(ModelAPIError, "SDK 请求模型服务失败"):
                    ask_agent("办公时间是什么？")

    def test_reports_sdk_error_when_generating_final_answer(self):
        tool_call = types.SimpleNamespace(
            id="call-3",
            function=types.SimpleNamespace(
                name="search_knowledge",
                arguments='{"query": "报销流程"}',
            ),
        )
        assistant_message = types.SimpleNamespace(
            content=None,
            tool_calls=[tool_call],
        )
        sdk_api_error = type("APIError", (Exception,), {})
        fake_openai, completions = make_fake_openai(
            types.SimpleNamespace(
                choices=[types.SimpleNamespace(message=assistant_message)]
            ),
            sdk_api_error("simulated final answer failure"),
        )
        fake_openai.APIError = sdk_api_error

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            with patch.dict(sys.modules, {"openai": fake_openai}):
                with self.assertRaisesRegex(
                    ModelAPIError,
                    "根据查询结果生成回答时失败",
                ):
                    ask_agent("报销要准备什么？")

        self.assertEqual(completions.create.call_count, 2)


if __name__ == "__main__":
    unittest.main()
