"""读取运行程序需要的设置。"""

import os


def get_api_key():
    api_key = os.getenv("DEEPSEEK_API_KEY", "").strip()

    if not api_key:
        raise ValueError("缺少 DEEPSEEK_API_KEY 环境变量。")

    return api_key


def get_api_url():
    api_url = os.getenv(
        "DEEPSEEK_API_URL",
        "https://api.deepseek.com/v1/chat/completions",
    ).strip()

    if not api_url:
        raise ValueError("DEEPSEEK_API_URL 不能为空。")

    return api_url


def get_model():
    model = os.getenv("DEEPSEEK_MODEL", "deepseek-flash").strip()
    return model or "deepseek-flash"
