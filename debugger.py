1
# username = "yishay"
# def greet():
#     return f"Hello {username}!"
# print(greet())


# 2
# counts = {"a":1, "b":2, "c":3}
# for k in counts:
#     if counts[k] % 2 == 1:
#         del counts[k]    
# print(counts)


# 2
# counts = {"a": 1, "b": 2, "c": 3}

# for k in list(counts.keys()):
#     if counts[k] % 2 == 1:
#         del counts[k]

# print(counts)


# 3
# text = "debugging"
# print(text + "!")


4
# nums = [1, 2, 3]
# for i in range(0, len(nums)):
#     print(nums[i])


5
# config = {"host": "localhost", "port": 5432}
# print(config["host"])


6
# age = 12
# print(age + 5)


7
# user_input = "12.5"
# print(float(user_input))


8
# def ratio(a, b):
#     return a / b
# print(ratio(10, 2))


9
# import json
# print(json.dumps({"ok": True}))


10
# def down(n):
#     if n <= 0:
#         return "end!"
#     print(n)
#     return down(n - 1)
    
# print(down(5))


11
# x = 5
# while x > 0:
#     print(x)
#     x -= 1


12
# def add_item(item, bucket=None):
#     if bucket == None:
#       bucket = []
#       bucket.append(item)
#     return bucket

# print(add_item("a"))
# print(add_item("b"))