import os
import unittest
from unittest.mock import patch

from app.config import get_api_key, get_client_mode, get_model


class GetAPIKeyTests(unittest.TestCase):
    def test_returns_api_key_from_environment(self):
        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-key"}):
            self.assertEqual(get_api_key(), "test-key")

    def test_reports_error_when_api_key_is_missing(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(ValueError, "DEEPSEEK_API_KEY"):
                get_api_key()


class GetClientModeTests(unittest.TestCase):
    def test_uses_http_mode_by_default(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(get_client_mode(), "http")

    def test_reads_sdk_mode_from_environment(self):
        with patch.dict(os.environ, {"DEEPSEEK_CLIENT_MODE": "sdk"}):
            self.assertEqual(get_client_mode(), "sdk")

    def test_rejects_unknown_mode(self):
        with patch.dict(os.environ, {"DEEPSEEK_CLIENT_MODE": "other"}):
            with self.assertRaisesRegex(ValueError, "http 或 sdk"):
                get_client_mode()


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
