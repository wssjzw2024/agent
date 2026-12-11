"""Python 小练习：把字典转换成 JSON 文字，再读回来。"""

import json


person = {
    "name": "小明",
    "role": "Python 学习者",
}

json_text = json.dumps(person, ensure_ascii=False)
print(f"JSON 文字：{json_text}")

restored_person = json.loads(json_text)
print(f"读回的姓名：{restored_person['name']}")
