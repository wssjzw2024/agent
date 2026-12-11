# 零基础学习路线

这份项目按“先学一点，再改一点”的方式进行。暂时不要求一次看懂所有代码，也不需要先学完 Python。

## 每次学习的节奏

1. 先读本页对应的小知识点。
2. 运行一条命令，观察结果。
3. 只改一个小地方，再运行测试。
4. 用自己的话记下刚学会的内容。

## 第 1 课：认识项目和 Python 命令

先知道这几个概念：

- Python 是运行程序的语言。
- `.venv` 是项目自己的 Python 环境，依赖安装在里面。
- 后缀为 `.py` 的文件用于保存 Python 代码。

先查看 Python 版本：

```powershell
Set-Location D:\agent
\.venv\Scripts\python.exe --version
```

再运行 Python 自带的简单指令：

```powershell
.\.venv\Scripts\python.exe -c "print('你好，Python')"
```

`print` 的作用是把文字显示在屏幕上。`-c` 表示直接运行引号里的 Python 代码。

## 第 2 课：认识文件和目录

当前 `app/` 目录只保留了空的 `__init__.py`，用于标记 Python 包。后续每次学习再增加一个小文件，不预先放入完整程序。

可以列出项目文件：

```powershell
Get-ChildItem
Get-ChildItem app
```

## 第 3 课：逐步添加代码

接下来先学习变量、文字、数字、条件和函数。掌握一个概念后，会在 `app/` 中添加一个很小的练习，再运行它观察结果。

命令行问答、API 配置和模型调用会放到后续步骤，届时再解释所需代码。

## 学习记录

- 学到的概念：
- 自己运行过的命令：
- 还不明白的问题：
