# print(type(10))       # <class 'int'>
# print(type(0.5))      # <class 'float'>
# print(type("hello"))  # <class 'str'>
# print(type(True))     # <class 'bool'>
# print(type(None))     # <class 'NoneType'>

# def add(a, b):
#     """返回两个数的和。"""
#     return a + b
#
# print(add.__doc__)   # 返回两个数的和。

#print("hello")      # hello
#
# a = 10
# print(a)            # 10
#
# b = True
# print(b)            # True

# num = 10
# print(f"num = {num}")     # num = 10
#
# pi = 3.14159
# print(f"{pi:.2f}")        # 3.14
#
# print(f"{num=}")          # num=10（调试神器，Python 3.8+）

# print("a", "b", sep="-")          # a-b
# print("第一行", end="\n\n")        # 输出后多空一行
# print("第二行")

# num = input("请输入一个整数: ") # input 返回的永远是字符串
# print(f"你输入的整数是 {num}, type = {type(num)}")

# 经典陷阱
# a = input("请输入第一个数: ")   # 输入 12
# b = input("请输入第二个数: ")   # 输入 30
# print(f"a + b = {a + b}")       # a + b = 1230（字符串拼接）

# a = input("请输入第一个数: ")   # 输入 12
# b = input("请输入第二个数: ")   # 输入 30
# # 先转换类型
# a = int(a)
# b = int(b)
# print(f"a + b = {a + b}")   # a + b = 42

# 类型转换
# print(int(float("12.5"))) # 直接int("12.5") 会报错
# print(bool("False")) # True, 因为"False"不是空字符串,非空字符串一律为真

# a = float(input("请输入第一个数字："))
# b = float(input("请输入第二个数字："))
# c = float(input("请输入第三个数字："))
# d = float(input("请输入第四个数字："))
# avg = (a + b + c + d) / 4
# print(f"平均值：{avg:.2f}")
# print("a", "b", sep="-") # a-b
# print("第一行", end="\n\n")        # 输出后多空一行
# print("第二行")

# 整除是向下取整，不是截断
# print(7 // 2) # 3
# print(-7 // 2) # -4

# 取余结果的符号跟随除数
# print(7 % 2) # 1
# print(-7 % 2) # 1
# print(7 % -2) # -1

# 乘方支持小数指数
# print(4 ** 2) # 16
# print(4 ** 0.5) # 2.0
# print(2 ** -1) # 0.5

# 一元负号优先级低于乘方
# print(-2 ** 2) # -4, 等价于-(2 ** 2)
# print((-2) ** 2) # 4

# 关系运算符
# a = 10
# b = 20
# print(a < b) # True
# print(a <= 10) # True
# print(a > b) # False
# print(a == 10.0) # True, 数值比较允许int与float混用
# print(a != b) # True

# 字符串比较: 按字典序比较（比较的是字符的Unicode,在ASCII范围内与字典序一致
# print("hello" < "world") # True
# print("abandon" < "ability") # True
# 注意:大写字母小于小写字母
# print("Z" < "a") # True
# 比较字符串内容直接用 "==" 运算符
# print("hello" == "hello") # True

# 浮点数不要直接用 "==" 运算符比较
# print(0.1 + 0.2) # 0.3
# print(0.1 + 0.2 == 0.3) # False
# 方法一：判断误差是否在允许范围内
# diff = abs((0.1 + 0.2) - 0.3)
# print(diff < 1e-9) # True
# 方法二：使用标准库中的math.isclose()函数
# import math
# print(math.isclose(0.1 + 0.2, 0.3, rel_tol=1e-9, abs_tol=1e-9)) # True

# round()函数采用银行家舍入法——四舍六入五取偶:小于5舍去，大于5进位，等于5时若后有非零数字进位，若后全零则按前一位奇偶决定（奇进偶舍）
# print(round(2.5)) # 2
# print(round(2.6)) # 3
# print(round(3.5)) # 4
# print(f"{2.675:.20f}") # 实际存储值2.67499999999999982236
# print(round(2.675, 2)) # 2.67而不是2.68
# 涉及金额计算时应使用decimal.Decimal

# 逻辑运算符
# a, b, c = 10, 20 ,30
# print(a<b and b<c) # True
# print(a<b and b>c) # False
# print(a>b or b>c) # False
# print(a<b or b>c) # True
# print(not a<b) # False

# 链式比较
# print(10 < 20 < 30) # True
# print(10 > 20 < 30) # False

# 短路求值
# print(10 > 20 and 10 / 0 == 1) # False,无报错
# print(10 < 20 or 10 / 0 == 1) # True,无报错

# and/or 返回的是操作数本身而非布尔值
# print(0 or "默认值") # "默认值"
# print("已填" or "默认值") # "已填"
# print(0 and 1) # 0
# print(1 and 2) # 2
# name = ""
# display = name or "匿名用户"
# print(display) # "匿名用户"

# 赋值运算符
# a = 10
# print(a == 10) # True
# 链式赋值
# a = b = 20
# print(a,b, sep="-") # 20-20
# 多元赋值
# x, y = 10, 20
# print(x, y, sep=", ") # 10, 20
# 交换两个变量的值
# a, b = 10, 20
# print(a, b, sep=", ") # 10, 20
# a, b = b, a
# print(a, b, sep=", ") # 20, 10

# 复合赋值运算符(无自增自减运算符i++,i--,++i,--i)
# a = 10
# a += 1 # 11
# a -= 2 # 9
# a *= 3 # 27
# a /= 4 # 6.75
# a //= 5 # 1

# 小练习
# celsius = 37.0
# fahrenheit = celsius * 9 / 5 + 32
# print(f"{fahrenheit:.2f}") # 98.60

