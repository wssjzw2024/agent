import os
import unittest
from unittest.mock import patch

from app.config import get_api_key


class GetAPIKeyTests(unittest.TestCase):
    def test_returns_api_key_from_environment(self):
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}):
            self.assertEqual(get_api_key(), "test-key")

    def test_reports_error_when_api_key_is_missing(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(ValueError, "OPENAI_API_KEY"):
                get_api_key()


if __name__ == "__main__":
    unittest.main()
