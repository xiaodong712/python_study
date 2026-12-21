'''
#访问字符串中的值
var1 = "hello world!"
var2 = "nihao!"

print("var1[0]:", var1[0])
print("var2[1:5]:", var2[1:5])

#字符串更新
var1 = "hello world!"
print("已更新字符串：", var1[:6] + "python!")
'''

'''
#转义字符
import time
for i in range(101):            #添加进度条图形和百分比
    bar = '[' + '=' * (i // 2) + ' ' * (50 - i // 2) + ']'
    print(f"\r{bar} {i:3}%", end='', flush=True)
    time.sleep(0.05)
print()
'''

'''
print('\'hello world!\'')                   #输出: 'hello world!'
print("hello world!\nHow are you?")        #输出: hello world
                                           #      How are you?
print("Hello, world!\tHow are you?")       #输出: Hello, world! How are you?    "\t"横向制表符
print("hello \b world!")               #输出: hello world      "\b"退格一个字符
print("hello \f world!")               #输出: hello,
                                       #      world      "\f"换页符
print("A对应的ASCII码为:", ord('A'))      #输出: A对应的ASCII码为: 65
print("\x41为A的ASCII代码")                 #A为A的ASCII码

decimal_number = 42
binary_number = bin(decimal_number)         #十进制转换为二进制
print('转换为二进制:', binary_number)       #转换为二进制: 0b101010
octal_number = oct(decimal_number)         #十进制转换为八进制
print('转换为八进制:', octal_number)       #转换为八进制: 0o52
hexadecimal_number = hex(decimal_number)   #十进制转换为十六进制
print('转换为十六进制:', hexadecimal_number)   #转换为十六进制: 0x2a
'''

'''
#字符串运算符
a = "Hello"
b = "World"

print("a + b 输出结果:", a + b)
print("a * 2 输出结果:", a * 2)
print("a[1] 输出结果:", a[1])
print("a[1:4] 输出结果:", a[1:4])

if ("H" in a):
    print("H在变量a中")
else:
    print("H不在变量a中")

if ("M" not in a):
    print("M不在变量a中")
else:
    print("M在变量a中")

print(r'\n')
print(R'\n')
'''

#字符串格式化
print("我叫%s , 今年%d岁" % ('张三', 18))

#三引号
para_str = """这是一个多行字符串的实例
多行字串符可以使用制表符
TAB( \t )
也可以使用换行符[ \n ]
"""
print(para_str)

# errHtml = '''
# <HTML><HEAD><TITLE>
# Friends CGI Demo</TITLE></HEAD>
# <BODY><H3>ERROR</H3>
# <B>%s</B><P>
# <FORM><INPUT TYPE=button VALUE=Back
# ONCLICK="window.history.back()"></FORM>
# </BODY></HTML>
# '''
# import sqlite3
# conn = sqlite3.connect('test.db')
# cursor = conn.cursor()
# cursor.execute('''
# CREATE TABLE users (  
# login VARCHAR(8), 
# uid INTEGER,
# prid INTEGER)
# ''')
# conn.commit()
# conn.close()

#f-string
