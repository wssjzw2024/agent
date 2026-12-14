"""第三个 Python 小练习：把输入的年龄转换成数字并计算。"""


def next_year(age):
    return age + 1


while True:
    age_text = input("你今年几岁？请输入数字：")

    try:
        age = int(age_text)
    except ValueError:
        print("输入无效，请输入数字，例如 20。")
    else:
        break

next_year_age = next_year(age)
print(f"明年你{next_year_age}岁。")

if age >= 18:
    print("你已满 18 岁。")
else:
    print("你还未满 18 岁。")
