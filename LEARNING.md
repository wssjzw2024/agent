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

基础练习统一放在 `app/basics/` 目录中。`app/` 目录还包含后续的配置、模型客户端和命令行入口。

可以列出项目文件：

```powershell
Get-ChildItem
Get-ChildItem app
```

## 第 3 课：变量和显示文字

打开 `app/basics/hello.py`，运行：

```powershell
.\.venv\Scripts\python.exe -m app.basics.hello
```

代码里的 `name` 是变量，可以把它理解成一个用名字标记的小盒子。`=` 把右边的文字放进变量。`print(...)` 会把内容显示在屏幕上。`f"你好，{name}！"` 会把变量的值放进大括号所在的位置。

可以尝试把 `"Python"` 改成自己的名字，再运行一次。

## 第 4 课：读取键盘输入

运行：

```powershell
.\.venv\Scripts\python.exe -m app.basics.greet
```

程序会停下来等待你输入名字。`input("你的名字是？")` 会显示提示，并把你输入的文字交给程序。这里的文字被放进 `name` 变量，再由 `print` 显示出来。

练习：把问候语改成 `很高兴认识你，{name}！`，保存后重新运行。

## 第 5 课：数字和简单计算

运行：

```powershell
.\.venv\Scripts\python.exe -m app.basics.age
```

输入一个数字，例如 `20`。`input` 收到的内容原本是文字，`int(age_text)` 会把它转换成整数。之后 `age + 1` 就是普通的加法。

练习：把程序改成计算两年后的年龄。可以把 `age + 1` 改为 `age + 2`。

## 第 6 课：根据条件做判断

继续运行 `app.basics.age`，分别输入 `17` 和 `18`，观察最后一行的不同结果。

`if age >= 18` 的意思是“如果年龄大于或等于 18”。条件成立时，Python 会运行缩进的下一行。否则会运行 `else` 下面缩进的内容。比较符号 `>=` 表示“大于或等于”。

练习：把判断年龄改成 `age >= 21`，试着输入 `20` 和 `21`。

## 第 7 课：把代码放进函数

运行 `app.basics.greet` 并输入名字，结果和之前一样。

`def greet(name):` 定义一个叫 `greet` 的函数。括号里的 `name` 是参数，代表调用函数时交给它的内容。`greet(name)` 是调用函数，程序会运行函数缩进部分的代码。

把程序最后一行改成 `greet("小明")` 再运行，观察它会如何打招呼。然后改回 `greet(name)`，让程序使用你输入的名字。

## 第 8 课：函数返回结果

运行 `app.basics.age`，输入年龄，程序仍会显示明年的年龄和年龄判断。

`next_year(age)` 接收一个年龄，`return age + 1` 把计算结果交还给调用它的代码。`next_year_age = next_year(age)` 把这个结果保存到变量里。函数可以负责计算，调用它的代码再决定如何使用结果。

练习：把函数改为计算三年后的年龄，并调整函数名，让名称和作用一致。

## 第 9 课：处理输入错误

运行 `app.basics.age`，输入 `abc`，程序会显示友好提示，而不是 Python 的错误回溯。再输入 `20`，正常计算仍然有效。

`int(...)` 遇到不能转换成数字的文字时会产生 `ValueError`。`try` 表示尝试运行一段可能出错的代码，`except ValueError` 负责处理这种错误。只有转换成功时，`else` 里的计算才会运行。

练习：把错误提示改成你觉得更容易理解的一句话，再分别用数字和文字试一次。

## 第 10 课：重复询问直到输入正确

运行 `app.basics.age`，先输入 `abc`，再输入 `20`。程序会提示第一次输入无效，然后再次询问。

`while True` 会重复运行缩进的代码。输入有效数字时，`break` 会结束循环，程序再继续计算年龄。输入无效时没有执行 `break`，所以会回到循环开头重新询问。

练习：输入两次错误内容，再输入一个数字，观察程序是否一直等到正确输入才计算。

## 第 11 课：列表和逐项处理

运行：

```powershell
.\.venv\Scripts\python.exe -m app.basics.shopping_list
```

`items = [...]` 创建一个列表，可以在里面放多项内容。`for item in items` 会依次取出每一项，并把当前内容放进 `item`。缩进的 `print(item)` 每次显示一项。

练习：在列表里再加一项，例如 `"鸡蛋"`，保存后重新运行。

## 第 12 课：字典和键值

运行：

```powershell
.\.venv\Scripts\python.exe -m app.basics.profile
```

字典用 `{}` 保存多组“键和值”。例如 `"name": "小明"` 中，`name` 是键，`小明` 是对应的值。使用 `profile['name']` 可以根据键取出值。

练习：在字典里添加一组 `"city": "你的城市"`，并用 `print` 显示它。

## 第 13 课：用字典做本地问答

运行：

```powershell
.\.venv\Scripts\python.exe -m app.basics.faq
```

试着输入 `你好`，再输入一个字典里没有的问题。`answers.get(question, 默认回答)` 会查找问题对应的答案。如果找不到，就使用第二个参数作为默认回答。

练习：在 `answers` 字典里加入一个新问题和回答，再运行程序验证。

## 第 14 课：把问答查找放进函数

再次运行 `app.basics.faq`，输入已知问题和未知问题，结果应和之前相同。

现在 `get_answer(question)` 专门负责查字典并返回答案。输入和显示仍由函数外面的代码处理。这样每段代码各自负责一件事，之后其他代码也可以调用 `get_answer`。

练习：把默认回答改成另一句话，分别输入已知问题和未知问题，观察只有未知问题的回答会改变。

## 第 15 课：第一次自动测试

运行测试：

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

`tests/test_faq.py` 里有两个测试，分别检查已知问题和未知问题。`assertEqual(实际结果, 预期结果)` 会检查两个结果是否相同。全部通过时，Python 会显示 `OK`。

`from app.basics.faq import get_answer` 会从 `app.basics.faq` 文件中拿到 `get_answer` 函数。`if __name__ == "__main__":` 表示只有直接运行 `app.basics.faq` 时才启动交互问答，被测试导入时不会等待输入。

练习：把测试里的问题改成一个不存在的问题，再运行测试，看看测试怎样报告结果。之后把问题改回来。

## 第 16 课：读取环境变量

运行测试：

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

`app.config` 用 `os.getenv("DEEPSEEK_API_KEY", "")` 读取系统环境变量。如果没有设置，函数会显示清楚的错误。密钥放在运行环境里，代码只读取它，不把真实密钥写进文件。模型名称默认是 `deepseek-flash`，也可以用 `DEEPSEEK_MODEL` 环境变量覆盖。

测试用 `patch.dict` 临时准备一个假密钥，检查读取和缺失两种情况。测试结束后，临时设置会自动恢复。

可以在 PowerShell 当前窗口设置环境变量：

```powershell
$env:DEEPSEEK_API_KEY = "你的 DeepSeek API 密钥"
```

默认模型是 `deepseek-flash`。如果要覆盖它，再设置 `$env:DEEPSEEK_MODEL`。练习：先运行测试，再在 PowerShell 中查看 `$env:DEEPSEEK_API_KEY`。不要把真实密钥发到聊天中或提交到 Git。

## 第 17 课：认识 JSON

运行：

```powershell
.\.venv\Scripts\python.exe -m app.basics.json_demo
```

JSON 是程序之间交换数据时常用的文字格式。`json.dumps(字典)` 把 Python 字典转换成 JSON 文字。`json.loads(文字)` 再把 JSON 文字读回 Python 数据。`ensure_ascii=False` 让中文直接显示。

练习：给 `person` 添加一个 `"city"` 键，再运行程序，看看 JSON 文字里是否包含它。

## 第 18 课：发送问题给模型

`app.client` 负责把问题发给 DeepSeek 服务。真实请求需要 API 密钥，模型名称默认使用 `deepseek-flash`。需要选择其他模型时再设置 `DEEPSEEK_MODEL`。

`Request` 把网址、JSON 数据和请求头放在一起。请求头中的 `Authorization` 用来发送密钥。`urlopen` 发送网络请求。服务返回 JSON 后，程序从 `choices` 中取出回答。设置 `DEEPSEEK_CLIENT_MODE=sdk` 后，程序会改用 OpenAI Python SDK，由 SDK 负责组织 HTTP 请求并解析响应。

测试通过模拟服务响应来检查 HTTP 和 SDK 两种调用，不会连接网络，也不会产生 API 费用。SDK 依赖在安装项目时一并安装。

## 第 19 课：启动问答程序

在 PowerShell 中设置自己的 DeepSeek API 密钥，然后运行：

```powershell
$env:DEEPSEEK_API_KEY = "你的 DeepSeek API 密钥"
\.venv\Scripts\python.exe -m app.cli
```

程序会等待你输入问题。`app.cli` 是命令行入口，负责读取问题、调用 `ask_model` 并显示回答。`python -m app.cli` 表示让 Python 按模块方式运行 `app/cli.py`。

CLI 测试用模拟函数检查正常回答、空问题和请求失败，不会调用真实模型。

命令行问答、API 配置和模型调用会放到后续步骤，届时再解释所需代码。

## 学习记录

- 学到的概念：
- 自己运行过的命令：
- 还不明白的问题：
