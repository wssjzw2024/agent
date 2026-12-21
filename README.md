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
python -m app.basics.hello
```

也可以运行交互练习，输入名字后查看问候结果：

```powershell
python -m app.basics.greet
```

也可以运行数字练习，输入年龄查看明年的年龄：

```powershell
python -m app.basics.age
```

列表和循环练习：

```powershell
python -m app.basics.shopping_list
```

字典练习：

```powershell
python -m app.basics.profile
```

本地问答练习：

```powershell
python -m app.basics.faq
```

JSON 格式练习：

```powershell
python -m app.basics.json_demo
```

本地只读知识查询工具：

```powershell
python -m app.tools
```

输入“办公时间”“报销流程”或“密码重置”等问题关键词，查看模拟知识库的查询结果。

通过模型按需查询知识库：

```powershell
$env:DEEPSEEK_API_KEY = "你的 DeepSeek API 密钥"
python -m app.agent
```

这个 Agent 使用 SDK 进行工具调用。需要知道本地员工信息时，它会调用只读查询工具，再根据工具结果回答。
运行时会显示 INFO 日志，记录请求开始、工具调用结果和回答完成状态。日志不包含用户问题或 API 密钥。

每个步骤的说明和练习见 [LEARNING.md](LEARNING.md)。

## 当前学习进度

- Python 基础、命令行问答和离线测试已有入门内容。真实 API 调用需要配置本地密钥后验证。
- 单 Agent 已有调用只读知识工具的基础闭环，细节见 [PHASE1.md](PHASE1.md)。
- 工作流状态刚开始实现，当前学习重点是理解任务状态如何推进。
- 任务状态可以通过 `app.task_store` 保存到 JSON 文件，并在程序重新启动后恢复。
- 总体阶段状态和后续 LangChain、LangGraph、DeepAgents 学习顺序见 [ROADMAP.md](ROADMAP.md)。

建议先完成手写工作流，再用同一任务逐步学习 LangChain、LangGraph 和 DeepAgents，便于对照框架抽象与底层原理。

保存和恢复任务状态的最小示例：

```python
from app.task_store import load_task, save_task
from app.workflow import create_task

task = create_task("帮我整理报销材料")
save_task(task, "task.json")

restored_task = load_task("task.json")
print(restored_task)
```

示例会在当前目录生成 `task.json`。这是学习持久化状态的练习文件，不要把真实敏感数据写入仓库。

取消尚未完成的任务：

```python
from app.workflow import cancel_task, create_task

task = create_task("帮我整理报销材料")
cancel_task(task)
print(task)
```

取消后的任务状态是 `cancelled`。已经完成或已经取消的任务不能再次取消。

从文件恢复任务后继续执行：

```python
from app.task_store import load_task, save_task
from app.workflow import confirm_task, create_task

task = create_task("帮我整理报销材料")
save_task(task, "task.json")

restored_task = load_task("task.json")
confirm_task(restored_task)

print(restored_task)
```

读取出来的任务仍然是 Python 字典，可以继续传给工作流函数处理。

运行自动测试：

```powershell
python -m unittest discover -s tests
```

设置 DeepSeek API 密钥和模型名称时，在 PowerShell 当前窗口执行：

```powershell
$env:DEEPSEEK_API_KEY = "你的 DeepSeek API 密钥"
```

程序使用 DeepSeek 官方接口，默认模型是 `deepseek-flash`。默认通过 Python 自带的 `urllib` 发送 HTTP 请求。设置 `$env:DEEPSEEK_CLIENT_MODE = "sdk"` 可以改用 OpenAI Python SDK。恢复 HTTP 方式时设置为 `http`，或清除该变量。需要使用其他可用模型时，再设置 `$env:DEEPSEEK_MODEL`。密钥只保存在当前终端会话中，不要写入项目代码或提交到 Git。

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
├── app/              # 应用代码
│   ├── basics/       # Python 基础学习练习
│   │   ├── hello.py
│   │   ├── greet.py
│   │   ├── age.py
│   │   ├── shopping_list.py
│   │   ├── profile.py
│   │   ├── faq.py
│   │   └── json_demo.py
│   ├── config.py     # 读取模型 API 配置
│   ├── client.py     # 发送问题并读取模型回答
│   ├── cli.py        # 命令行问答入口
│   ├── agent.py      # 通过模型调用只读知识查询工具
│   └── tools.py      # 模拟员工知识库只读查询工具
├── tests/            # 自动化测试
├── PHASE1.md         # 阶段 1 任务说明
├── LEARNING.md       # 零基础学习路线
├── ROADMAP.md        # 总体路线图
└── pyproject.toml    # Python 项目配置
```
