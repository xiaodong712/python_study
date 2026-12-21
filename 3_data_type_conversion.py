#!/usr/bin/env python3

'''
#隐式类型转换 较低数据类型（整数）就会转换为较高数据类型（浮点数）以避免数据丢失
num_int = 123
num_flo = 1.23
num_str = "123"

num_new = num_int + num_flo

print("num_int 数据类型为:", type(num_int))
print("num_flo 数据类型为:", type(num_flo))

print("num_new值为:", num_new)
print("num_new 数据类型为:", type(num_new))

print("num_str 数据类型为:", type(num_str))
print(num_int + num_str)    #报错，不能将字符串与整数相加
'''

#显式类型转换
#int() 强制转换为整型
x = int(1)                  #x输出结果为 1
y = int(2.8)                #y输出结果为 2
z = int("3")                #z输出结果为 3

#float() 强制转换为浮点型
x = float(1)                #x输出结果为 1.0
y = float(2.8)              #y输出结果为 2.8
z = float("3")              #z输出结果为 3.0
w = float("3.14")           #w输出结果为 3.14

#str() 强制转换为字符串
x = str("s1")               #x输出结果为  s1
y = str(2)                  #y输出结果为 2
z = str(3.14)               #z输出结果为 3.14

#整型和字符串运算可以用强制类型转换来完成
num_int = 123
num_str = "456"
print("num int 数据类型为:", type(num_int))
print("类型转换前，num_str 数据类型为:", type(num_str))

num_str = int(num_str)      #强制转换为整型
print("类型转换后，num_str 数据类型为:", type(num_str))

num_sum = num_int + num_str
print("num_int与num_str相加结果为:", num_sum)    #输出结果为 579
print("num_sum 数据类型为:", type(num_sum))    #输出结果为 <class 'int'>


