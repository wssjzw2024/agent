"""Application configuration loaded from environment variables."""

from dataclasses import dataclass
import math
import os


class ConfigurationError(ValueError):
    """Raised when required application configuration is missing or invalid."""


@dataclass(frozen=True)
class Settings:
    """Settings required to call an OpenAI-compatible chat API."""

    api_key: str
    model: str
    base_url: str
    timeout_seconds: float

    @classmethod
    def from_env(cls) -> "Settings":
        # 从当前系统环境读取配置，密钥不需要写进代码。
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key:
            raise ConfigurationError(
                "缺少 OPENAI_API_KEY。请复制 .env.example 的配置并设置环境变量。"
            )

        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()
        if not model:
            raise ConfigurationError("OPENAI_MODEL 不能为空。")

        base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").strip()
        if not base_url:
            raise ConfigurationError("OPENAI_BASE_URL 不能为空。")

        timeout_text = os.getenv("OPENAI_TIMEOUT_SECONDS", "30").strip()
        try:
            timeout_seconds = float(timeout_text)
        except ValueError as exc:
            raise ConfigurationError("OPENAI_TIMEOUT_SECONDS 必须是数字。") from exc
        if not math.isfinite(timeout_seconds) or timeout_seconds <= 0:
            raise ConfigurationError("OPENAI_TIMEOUT_SECONDS 必须是大于 0 的有限数字。")

        return cls(
            api_key=api_key,
            model=model,
            base_url=base_url.rstrip("/"),
            timeout_seconds=timeout_seconds,
        )
