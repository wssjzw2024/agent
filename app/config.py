"""读取运行程序需要的设置。"""

import os


def get_api_key():
    api_key = os.getenv("DEEPSEEK_API_KEY", "").strip()

    if not api_key:
        raise ValueError("缺少 DEEPSEEK_API_KEY 环境变量。")

    return api_key


def get_model():
    model = os.getenv("DEEPSEEK_MODEL", "").strip()

    if not model:
        raise ValueError("缺少 DEEPSEEK_MODEL 环境变量。")

    return model
