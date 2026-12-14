import os
import unittest
from unittest.mock import patch

from app.config import get_api_key, get_api_url, get_model


class GetAPIKeyTests(unittest.TestCase):
    def test_returns_api_key_from_environment(self):
        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            self.assertEqual(get_api_key(), "test-key")

    def test_reports_error_when_api_key_is_missing(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(ValueError, "DEEPSEEK_API_KEY"):
                get_api_key()


class GetAPIURLTests(unittest.TestCase):
    def test_returns_api_url_from_environment(self):
        environment = {
            "DEEPSEEK_API_URL": "https://relay.example.com/v1/chat/completions"
        }
        with patch.dict(os.environ, environment):
            self.assertEqual(
                get_api_url(),
                "https://relay.example.com/v1/chat/completions",
            )

    def test_uses_official_url_when_missing(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(
                get_api_url(),
                "https://api.deepseek.com/v1/chat/completions",
            )


class GetModelTests(unittest.TestCase):
    def test_returns_model_from_environment(self):
        with patch.dict(os.environ, {"DEEPSEEK_MODEL": "test-model"}):
            self.assertEqual(get_model(), "test-model")

    def test_uses_default_when_model_is_missing(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(get_model(), "deepseek-flash")

    def test_uses_default_when_model_is_blank(self):
        with patch.dict(os.environ, {"DEEPSEEK_MODEL": "   "}):
            self.assertEqual(get_model(), "deepseek-flash")


if __name__ == "__main__":
    unittest.main()
