import unittest

from app.basics.faq import get_answer


class GetAnswerTests(unittest.TestCase):
    def test_returns_answer_for_known_question(self):
        self.assertEqual(get_answer("你好"), "你好，很高兴认识你！")

    def test_returns_default_for_unknown_question(self):
        self.assertEqual(get_answer("早上好"), "我还不知道这个问题的答案。")


if __name__ == "__main__":
    unittest.main()
