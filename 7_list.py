#!/usr/bin/python3

'''
#访问列表中的值
list = ['red', 'green', 'blue', 'yellow', 'white', 'black']
print(list[0])
print(list[1])
print(list[2])
print(list[-1])
print(list[-2])
print(list[-3])

#截取字符
nums = [10, 20, 30, 40, 50, 60, 70, 80, 90]
print(nums[0:4])      #输出: [10, 20, 30, 40]
print(nums[1:-2])     #输出: [20, 30, 40, 50, 60, 70]

#更新列表
list = ['Google', 'Apple', 1997, 2000]
print("第三个元素为:", list[2])      #输出: 第三个元素为: 1997
list[2] = 2001
print("更新后的第三个元素为:", list[2])      #输出: 更新后的第三个元素为: 2001
list.append('Microsoft')      #在列表末尾添加新元素
print("更新后的列表为:", list)      #输出: 更新后的列表为: ['Google', 'Apple', 2001, 2000, 'Microsoft']

#删除列表元素
print("删除前的列表为:", list)      #输出: 删除前的列表为: ['Google', 'Apple', 2001, 2000, 'Microsoft']
del list[2]      #删除列表中第三个元素
print("删除后的列表为:", list)      #输出: 删除后的列表为: ['Google', 'Apple', 2000, 'Microsoft']
'''

#列表比较
import operator
a = [1, 2]
b = [2, 3]
c = [2, 3]
print("operator.eq(a, b):", operator.eq(a, b))
print("operator.eq(c, b):", operator.eq(c, b))
print("operator.ne(a, b):", operator.ne(a, b))
