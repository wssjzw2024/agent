"""Command-line entry point for the learning project."""

import argparse
import json
import logging
import sys

from app.client import ModelAPIError, ModelClient
from app.config import ConfigurationError, Settings


logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="向模型发送一个问题并输出结构化结果。")
    parser.add_argument("prompt", nargs="?", help="要发送给模型的问题")
    return parser


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    args = build_parser().parse_args(argv)
    if args.prompt is None:
        try:
            prompt = input("问题：").strip()
        except EOFError:
            print("错误：没有读取到问题。", file=sys.stderr)
            return 2
    else:
        prompt = args.prompt.strip()
    if not prompt:
        print("错误：问题不能为空。", file=sys.stderr)
        return 2

    # 命令行入口负责把配置、客户端和用户输入连接起来。
    try:
        settings = Settings.from_env()
        answer = ModelClient(settings).ask(prompt)
    except ConfigurationError as exc:
        print(f"配置错误：{exc}", file=sys.stderr)
        return 2
    except (ModelAPIError, ValueError) as exc:
        logger.error("模型请求失败：%s", exc)
        print(f"请求失败：{exc}", file=sys.stderr)
        return 1

    print(json.dumps({"answer": answer}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
