# 零基础学习路线

这份项目按“先学一点，再改一点”的方式进行。暂时不要求一次看懂所有代码，也不需要先学完 Python。

## 每次学习的节奏

1. 先读本页对应的小知识点。
2. 运行一条命令，观察结果。
3. 只改一个小地方，再运行测试。
4. 用自己的话记下刚学会的内容。

## 第 1 课：运行 Python 程序

先知道这几个概念：

- Python 是运行程序的语言。
- `.venv` 是项目自己的 Python 环境，依赖安装在里面。
- `python -m app.cli` 表示运行 `app` 包里的 `cli.py`。
- 引号里的文字是传给程序的问题。

运行：

```powershell
Set-Location D:\agent
.\.venv\Scripts\python.exe -m app.cli "你好"
```

没设置 API 密钥时，程序会提示缺少 `OPENAI_API_KEY`。这是预期结果，可以先观察错误提示，不需要马上调用模型。

## 第 2 课：看懂命令行入口

打开 `app/cli.py`，按这个顺序看：

1. `build_parser` 负责读取用户输入。
2. `main` 是程序的主要流程。
3. `Settings.from_env()` 读取配置。
4. `ModelClient(settings).ask(prompt)` 发出问题。
5. `print` 显示答案，`return` 的数字表示程序是否成功。

Python 基础词汇：

- `def` 定义一个函数。
- 函数括号里的名称是输入，例如 `prompt`。
- 缩进表示代码属于哪个函数或条件。
- `if` 根据条件选择要运行的代码。
- `try` 和 `except` 用来处理可能发生的错误。

## 第 3 课：配置和字典

打开 `app/config.py`：

- `os.getenv("OPENAI_MODEL", "gpt-4o-mini")` 从环境变量读取模型名，没有设置时使用默认值。
- `Settings` 把多项配置放在一起。
- `ConfigurationError` 是项目用来说明配置问题的错误类型。

打开 `app/client.py`：

- `payload` 是 Python 字典，用来组织要发送的数据。
- `json.dumps` 把字典变成 JSON 文字。
- API 返回 JSON 后，程序读取其中的回答文字。

## 第 4 课：测试

运行全部测试：

```powershell
.\.venv\Scripts\python.exe -m pytest
```

测试文件放在 `tests/` 中。`test_` 开头的函数会被 pytest 自动发现。当前测试用假响应检查程序逻辑，因此不需要 API 密钥，也不会产生 API 费用。

## 接下来

完成以上观察后，再配置自己的 API 密钥并尝试一次真实提问。下一次改代码时，只做一个小改动，例如调整默认模型名称或修改空问题的提示，再运行测试确认结果。
