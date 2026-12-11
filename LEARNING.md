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

## 第 3 课：变量和显示文字

打开 `app/hello.py`，运行：

```powershell
.\.venv\Scripts\python.exe -m app.hello
```

代码里的 `name` 是变量，可以把它理解成一个用名字标记的小盒子。`=` 把右边的文字放进变量。`print(...)` 会把内容显示在屏幕上。`f"你好，{name}！"` 会把变量的值放进大括号所在的位置。

可以尝试把 `"Python"` 改成自己的名字，再运行一次。

## 第 4 课：读取键盘输入

运行：

```powershell
.\.venv\Scripts\python.exe -m app.greet
```

程序会停下来等待你输入名字。`input("你的名字是？")` 会显示提示，并把你输入的文字交给程序。这里的文字被放进 `name` 变量，再由 `print` 显示出来。

练习：把问候语改成 `很高兴认识你，{name}！`，保存后重新运行。

## 第 5 课：数字和简单计算

运行：

```powershell
.\.venv\Scripts\python.exe -m app.age
```

输入一个数字，例如 `20`。`input` 收到的内容原本是文字，`int(age_text)` 会把它转换成整数。之后 `age + 1` 就是普通的加法。

练习：把程序改成计算两年后的年龄。可以把 `age + 1` 改为 `age + 2`。

## 第 6 课：根据条件做判断

继续运行 `app.age`，分别输入 `17` 和 `18`，观察最后一行的不同结果。

`if age >= 18` 的意思是“如果年龄大于或等于 18”。条件成立时，Python 会运行缩进的下一行。否则会运行 `else` 下面缩进的内容。比较符号 `>=` 表示“大于或等于”。

练习：把判断年龄改成 `age >= 21`，试着输入 `20` 和 `21`。

命令行问答、API 配置和模型调用会放到后续步骤，届时再解释所需代码。

## 学习记录

- 学到的概念：
- 自己运行过的命令：
- 还不明白的问题：
