# 企业级 Agent 学习项目

这个项目按照 [ROADMAP.md](ROADMAP.md) 逐阶段学习并构建企业级后端 Agent。

当前处于阶段 0 的项目初始化，已准备 Python 包结构、虚拟环境配置和基础测试配置。

## 本地开发

在 PowerShell 中执行：

```powershell
Set-Location D:\agent
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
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
├── tests/            # 自动化测试
├── PHASE1.md         # 阶段 1 任务说明
├── ROADMAP.md        # 总体路线图
└── pyproject.toml    # Python 项目和测试配置
```
