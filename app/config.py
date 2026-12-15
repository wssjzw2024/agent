"""读取运行程序需要的设置。"""

import os


def get_api_key():
    api_key = os.getenv("DEEPSEEK_API_KEY", "").strip()

    if not api_key:
        raise ValueError("缺少 DEEPSEEK_API_KEY 环境变量。")

    return api_key


def get_model():
    model = os.getenv("DEEPSEEK_MODEL", "deepseek-flash").strip()
    return model or "deepseek-flash"


def get_client_mode():
    mode = os.getenv("DEEPSEEK_CLIENT_MODE", "http").strip().lower()

    if mode not in {"http", "sdk"}:
        raise ValueError("DEEPSEEK_CLIENT_MODE 只能是 http 或 sdk。")

    return mode
