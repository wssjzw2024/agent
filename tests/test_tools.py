import unittest

from app.tools import search_knowledge


class SearchKnowledgeTests(unittest.TestCase):
    def test_returns_answer_for_known_keyword(self):
        self.assertEqual(
            search_knowledge("请问报销流程是什么？"),
            "提交报销申请时，需要附上发票并填写报销表。",
        )

    def test_returns_none_for_unknown_question(self):
        self.assertIsNone(search_knowledge("附近有什么餐厅？"))

    def test_rejects_empty_question(self):
        with self.assertRaisesRegex(ValueError, "不能为空"):
            search_knowledge("   ")

    def test_rejects_non_text_question(self):
        with self.assertRaisesRegex(TypeError, "必须是文字"):
            search_knowledge(None)


if __name__ == "__main__":
    unittest.main()
