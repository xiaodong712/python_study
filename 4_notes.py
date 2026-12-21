#单行注释
# 这是一个注释
print("hello world！")
# 这也是注释

#多行注释

#使用三个单引号
'''
这是多行注释用三个单引号
这是多行注释用三个单引号
这是多行注释用三个单引号
'''
print("hello world！")

#使用三个双引号
"""
这是多行注释用三个双引号
这是多行注释用三个双引号
这是多行注释用三个双引号
"""
print("hello world！")

#Docstring文档字符串

import inspect

def add(a, b):
    """返回两个数的和"""  
    return a + b

#通过.__doc__属性获取函数的文档字符串
print(add.__doc__)

#使用help()查看文档
help(add)

#使用inspect()模块提取文档
print(inspect.getdoc(add))

#多行Docstring
def calculate(a, b, operation = "add"):
    """
    执行数学运算
    参数:
        a: 第一个数字
        b: 第二个数字
        operation: 操作类型，可选 "add", "subtract", "multiply"

    返回:
        计算结果
    """
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    else:
        raise ValueError("不支持的操作")
    
#查看完整文档
help(calculate)
print(inspect.getdoc(calculate))

#类的Docstring
class Person:
    """这是一个表示人的类, 表示一个人的基本信息"""
    def __init__(self, name, age):
        """
        初始化Person对象
        参数:
            name: 人的姓名
            age: 人的年龄
        """
        self.name = name
        self.age = age
    def introduce(self):
        """介绍这个人"""
        return f"我是{self.name}，我今年{self.age}岁"
    
print(Person.__doc__)
print(Person.introduce.__doc__)