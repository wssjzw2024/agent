# 企业级 Agent 学习项目

这个项目按照 [ROADMAP.md](ROADMAP.md) 逐阶段学习并构建企业级后端 Agent。

这是一个边学习 Python、边逐步构建后端 Agent 的项目。请按 [零基础学习路线](LEARNING.md) 从基础练习开始。

## 本地开发

第一次使用时创建虚拟环境并安装项目：

在 PowerShell 中执行：

```powershell
Set-Location D:\agent
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
```

目前从变量和 `print` 开始。运行第一个小练习：

```powershell
python -m app.hello
```

也可以运行交互练习，输入名字后查看问候结果：

```powershell
python -m app.greet
```

也可以运行数字练习，输入年龄查看明年的年龄：

```powershell
python -m app.age
```

列表和循环练习：

```powershell
python -m app.shopping_list
```

字典练习：

```powershell
python -m app.profile
```

本地问答练习：

```powershell
python -m app.faq
```

JSON 格式练习：

```powershell
python -m app.json_demo
```

每个步骤的说明和练习见 [LEARNING.md](LEARNING.md)。

运行自动测试：

```powershell
python -m unittest discover -s tests
```

设置 DeepSeek API 密钥和模型名称时，在 PowerShell 当前窗口执行：

```powershell
$env:DEEPSEEK_API_KEY = "你的 DeepSeek API 密钥"
$env:DEEPSEEK_API_URL = "你的中转地址/v1/chat/completions"
```

如果使用 DeepSeek 官方接口，可以不设置 `DEEPSEEK_API_URL`，程序会使用官方地址。使用中转服务时，把 `DEEPSEEK_API_URL` 设置为中转服务提供的完整 Chat Completions 地址。

程序默认使用 `deepseek-flash`，需要使用其他可用模型时，再设置 `$env:DEEPSEEK_MODEL`。密钥只保存在当前终端会话中，不要写入项目代码或提交到 Git。

启动问答程序：

```powershell
python -m app.cli
```

程序提示后输入问题。退出时按 `Ctrl+C`。

退出虚拟环境：

```powershell
deactivate
```

## 目录结构

```text
.
├── app/              # Python 学习练习和后续应用代码
│   ├── hello.py      # 第一个变量与文字输出练习
│   ├── greet.py      # 读取键盘输入并打招呼
│   ├── age.py        # 文字转数字、计算和条件判断
│   ├── shopping_list.py  # 列表和 for 循环
│   ├── profile.py    # 字典和键值
│   ├── faq.py        # 使用字典查找本地问答
│   ├── config.py     # 读取模型 API 配置
│   ├── client.py     # 发送问题并读取模型回答
│   ├── cli.py        # 命令行问答入口
│   └── json_demo.py  # 字典与 JSON 互相转换
├── tests/            # 自动化测试
├── PHASE1.md         # 阶段 1 任务说明
├── LEARNING.md       # 零基础学习路线
├── ROADMAP.md        # 总体路线图
└── pyproject.toml    # Python 项目配置
```
