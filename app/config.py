"""读取运行程序需要的设置。"""

import os


def get_api_key():
    api_key = os.getenv("OPENAI_API_KEY", "").strip()

    if not api_key:
        raise ValueError("缺少 OPENAI_API_KEY 环境变量。")

    return api_key


def get_model():
    model = os.getenv("OPENAI_MODEL", "").strip()

    if not model:
        raise ValueError("缺少 OPENAI_MODEL 环境变量。")

    return model
