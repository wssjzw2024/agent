# 企业级 Agent 学习项目

这个项目按照 [ROADMAP.md](ROADMAP.md) 逐阶段学习并构建企业级后端 Agent。

当前处于阶段 0，已经具备命令行模型问答程序的最小实现。
如果你是 Python 初学者，请从 [零基础学习路线](LEARNING.md) 开始，按小步骤阅读和运行项目。

## 本地开发

第一次使用时创建虚拟环境并安装项目：

在 PowerShell 中执行：

```powershell
Set-Location D:\agent
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

设置模型 API 配置。可以在 PowerShell 中执行：

```powershell
$env:OPENAI_API_KEY = "你的 API 密钥"
$env:OPENAI_MODEL = "gpt-4o-mini"
```

`.env.example` 是配置名称和值的参考样例。程序直接读取 PowerShell 环境变量，不会自动加载 `.env` 文件。

发送一个问题：

```powershell
python -m app.cli "请用一句话介绍人工智能"
```

成功时输出 JSON：

```json
{"answer":"模型返回的回答"}
```

运行测试：

```powershell
python -m pytest
```

退出虚拟环境：

```powershell
deactivate
```

## 目录结构

```text
.
├── app/              # 应用代码
│   ├── cli.py        # 命令行入口
│   ├── client.py     # 模型 API 客户端
│   └── config.py     # 环境变量配置
├── tests/            # 自动化测试
├── .env.example      # 配置示例
├── PHASE1.md         # 阶段 1 任务说明
├── LEARNING.md       # 零基础学习路线
├── ROADMAP.md        # 总体路线图
└── pyproject.toml    # Python 项目和测试配置
```
