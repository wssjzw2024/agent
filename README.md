# 企业级 Agent 学习项目

这个项目按照 [ROADMAP.md](ROADMAP.md) 逐阶段学习并构建企业级后端 Agent。

当前从空的应用代码开始，按 [零基础学习路线](LEARNING.md) 一边学习 Python，一边逐步添加功能。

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

目前先学习 Python 基础和项目命令。应用功能和测试会在后续学习步骤中逐项添加。

退出虚拟环境：

```powershell
deactivate
```

## 目录结构

```text
.
├── app/              # 后续逐步添加应用代码
├── PHASE1.md         # 阶段 1 任务说明
├── LEARNING.md       # 零基础学习路线
├── ROADMAP.md        # 总体路线图
└── pyproject.toml    # Python 项目配置
```
