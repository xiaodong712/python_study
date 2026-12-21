#!/usr/bin/python3
'''
#标识符
def is_valid_identifier(name):
    try:
        exec(f"{name} = None")
        return True
    except:
        return False
    
#print(is_valid_identifier("2var"))
print(is_valid_identifier("var2"))
print(is_valid_identifier("var-2"))
'''

"""
#多行语句

one = 1
two = 2
three = 3
total = one + \
        two + \
        +three
print(total)
"""

'''
#行与缩进
if True:
    print ("Answer")
    print ("True")
else:
    print ("Answer")
 print ("False")
'''

'''
#字符串
str = '123456789'
print(str)
print(str[0:-1])                #输出第一个到倒数第二个的所有字符
print(str[0])                   #输出第一个字符
print(str[2:5])                 #输出从第三个到第六个的字符（不包含第六个字符）
print(str[2:])                  #输出从第三个开始后的所有字符
print(str[1:5:2])               #输出从第二个到第五个字符且每隔一个的字符，（步长为2）
print(str * 2)                  #输出字符串的重复
print(str + 'hello')            #输出字符串的拼接

print('-----------------')
print('hello\nworld')           #使用转义字符\n实现换行
print(r'hello\nworld')         #使用原始字符串，不转义特殊字符
'''

''''
#等待用户输入
input("\n\n按下enter键结束")
'''

'''
#同一行显示多条语句
import sys; x = 'hello world'; sys.stdout.write(x + '\n')
'''

'''
#print输出
#print 默认输出是换行的，如果要实现不换行需要在变量末尾加上 end=""：
x = "a"
y = "b"
#换行输出
print(x)
print(y)
print('-----------------')
#不换行输出
print(x, end = " ")
print(y, end = " ")
print()
'''

'''
#
#import 与 from...import
#导入sys模块
import sys
print('===========python import mode===========')
print('命令行参数为:')
for i in sys.argv:
    print(i)
print('\n python路径为:', sys.path)

#导入sys的argv和path成员
from sys import argv, path     #导入特定的成员
print('===========python from import===========')
print('path', path)
'''