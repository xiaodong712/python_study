'''
#打印字符串
print("hello world")

#输出变量值
i = 256 * 256
print('i的值为:', i)

#定义变量并进行简单的数学运算
x = 3
y = 2
z = x + y
print(z)

#定义一个列表并打印其中的元素
my_list = ['Google', 'Apple', 'Taobao']
print(my_list[0])               #输出Google
print(my_list[1])               #输出Apple
print(my_list[2])               #输出Taobao

#使用for循环打印数字0到4
for i in range(5):
    print(i)

#根据条件输出不同的结果
x = 6
if x > 10:
    print("x大于10")
else:
    print("x小于等于10")
'''
    
#斐波那契数列
#两个元素的总和确定下一个元素
# a, b = 0, 1
# while b < 10:
#     print(b)
#     a, b = b, a + b


# n = 10
# a, b = 0, 1
# for i in range(n):
#     print(b)
#     a, b = b, a + b

#end关键字
#斐波那契数列
#两个元素的总和确定下一个元素
a, b = 0, 1
while b < 100:
    print(b, end=',')
    a, b = b, a + b



















