'''
#创建元组
tup1 = ('Google', 'Apple', 1997, 2000)
tup2 = (1, 2, 3, 4, 5)
tup3 = "a", "b", "c", "d"
print(tup1)
print(tup2)
print(tup3)
print(type(tup3))

#创建只有一个元素的元组
tup1 = (50)
print(type(tup1))

tup2 = (50,)
print(type(tup2))

tup3 = 50,
print(type(tup3))

#使用tuple()函数创建元组
print(tuple([1, 2, 3]))
print(tuple("hello"))
print(tuple(range(5)))

#访问元组
tup1 = ('Google', 'Apple', 1997, 2000)
tup2 = (1, 2, 3, 4, 5, 6, 7)

print("tup1[0]:", tup1[0])
print("tup1[-1]:", tup1[-1])
print("tup2[1:5]", tup2[1:5])

#元组索引与切片
tup = ('Google', 'Apple', 'Taobao', 'Baidu', 'Weixin', 'Wiki')
print(tup[1])
print(tup[-2])
print(tup[1:])
print(tup[1:4])
print(tup[::2])
print(tup[::-1])

#修改元祖, 元组是不可变对象, 不能直接通过索引修改元素
tup1 = (12, 34.56)
tup2 = ('ab', 'xyz')

#连接两个元组
tup3 = tup1 + tup2
print(tup1)
print(tup2)
print(tup3)

#通过列表间接修改元祖
tup = ('Google', 'Apple', 'Taobao')
#将元组转换为列表
tup_list = list(tup)
print(tup_list)
#修改列表中的元素
tup_list[0] = 'Baidu'
tup_list.append('Python')

#将列表转换为元组
tup = tuple(tup_list)
print(tup)

#删除元组
tup = ('Google', 'Apple', '1997', '2000')
print(tup)
del tup
#再次访问已删除的元组会报错
#print(tup)

#如果还有其他变量引用该元组，对象仍然可以使用
tup1 = (1, 2, 3)
tup2 = tup1
del tup1
print(tup2)

#元祖运算符
a = (1, 2, 3)
b = (4, 5, 6)

original = a
a += b
print(a)
print(original)

#遍历元祖
tup = ('Google', 'Apple', 'Taobao')
for index, item in enumerate(tup):              #enumerate()函数可以同时获取元组的索引和元素
    print(index, item)

#元祖的打包与解包
person = ('张三', 18, '男')

#解包
name, age, sex = person
print(name)
print(age)
print(sex)

#使用*进行扩展解包
numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers
print(first)
print(middle)
print(last)
print(type(middle))

#交换变量
a = 10
b = 20
a, b = b, a
print(a)
print(b)

#拓展解包的不同位置
numbers = (1, 2, 3, 4, 5)
#收集末尾的元素
first, *reset = numbers
print(first, reset)
#收集开头的元素
*reset, last = numbers
print(reset, last)

#收集中间的元素
first, *middle, last = numbers
print(first, middle, last)

#没有剩余元素的扩展解包
first, *middle, last = (1, 2)
print(first, middle, last)

#忽略不需要的元素
person = ('张三', 18, '男')
name, _, sex = person
print(name)
print(sex)

#忽略多个不需要的元素
numbers = (1, 2, 3, 4, 5)
first, *_, last = numbers
print(first, last)

#嵌套元组解包
person = ('张三', (18, '男'))
name, (age, sex) = person
print("名字：", name)
print("年龄：", age)
print("性别：", sex)    

#使用*解包并合并元组
tup1 = (1, 2, 3)
tup2 = (4, 5, 6)
result = (*tup1, *tup2)
print(result)

#解包并添加元素
tup1 = (1, 2, 3)
result = (4, *tup1, 5, 6)
print(result)

#合并不同的可迭代对象
tup = (1, 2)
items = [3, 4]
result = (*tup, *items, *range(5, 8))
print(result)
'''

'''
#函数参数打包
def show_args(*args):
    print(args)
    print(type(args))

show_args(1, 2, 3, 4, 5)

#计算任意数量参数总和
def calculate_sum(*args):
    return sum(args)

print(calculate_sum(1, 2, 3))
print(calculate_sum(40, 50, 60))
print(calculate_sum())

#函数参数解包
def introduce(name, age, language):
    print("名字：", name)
    print("年龄：", age)
    print("语言：", language)

person = ('张三', 18, 'Python')
introduce(*person)

#嵌套元组
tup = ((1,2), (3,4), (5,6))
print(tup[0])
print(tup[1][0])
print(tup[2][1])

#遍历嵌套元组
student = (
    ('Tom', 90),
    ('Lily', 85),
    ('Mike', 95)
)
for name, score in student:
    print(f"{name}: {score}")

#元祖内置函数
numbers = (2, 10, 8)
strings = ('2', '10', '8')
print(max(numbers))
print(max(strings))
print(min(numbers))
print(min(strings))

#元祖方法
tup = (1, 2, 3, 2, 4, 2)
print(tup.count(2))
print(tup.count(5))
print(tup.index(2))
print(tup.index(2, 2))              #从索引2开始查找

#为了避免异常，可以先使用in运算符检查元素是否存在元组中
tup = (10, 20, 30, 40, 50)
value = 20
if value in tup:
    print(tup.index(value))
else:
    print("元素不存在")

#元组的不可变性
#变量重新赋值不等于修改元素
tup = ('h', 'e', 'l', 'l', 'o')
original = tup
tup = (1, 2, 3)
print(original)
print(tup)
print(original is tup)

#元组中的可变对象, 元组的不可变性并不意味着其中所有嵌套对象都是不可变的
#修改元祖中的列表
tup = (1, 2, [3, 4])
#保存元祖中的列表引用
items = tup[2]
print(tup)

#修改列表内容
items.append(5)
print(tup)

#判断是否仍然是同一个列表
print(items is tup[2])

#元组可以作为字典的键吗？
#可以，当元祖中所有的元素都是可哈希对象时，该元组也可以作为字典的键，或者作为集合中的元素
location = {
    (0, 0): 'Origin',
    (10, 20): 'Point A',
    (30, 40): 'Point B' 
}
print(location[(10, 20)])

#元组中包含列表等不可哈希对象时，该元祖不能作为字典的键
#data = {(1, [2, 3]): 'test'}                    #TypeError: unhashable type: 'list'
'''
#元组的实际应用
#存储固定结构的数据
point = (10, 20)                #二维坐标
color = (255, 0, 0)             #RGB颜色值
date = (2026, 10, 1)            #日期元组

x, y = point
r, g, b = color
year, month, day = date

print(x, y)
print(r, g, b)
print(year, month, day)

#函数返回多个返回值
def calculate(a, b):
    return a + b, a - b, a * b, a / b
result = calculate(10, 2)
print(result)
print(type(result))

#对返回的多个值进行解包
sum, diff, prod, div = result
print(f"和：{sum}")
print(f"差：{diff}")
print(f"积：{prod}")
print(f"商：{div}")
