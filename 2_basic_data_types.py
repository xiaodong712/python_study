'''
#python3基本数据类型
counter = 100
miles = 1000.0
name = '张三'
print(counter)
print(miles)
print(name)

#多个变量赋值，允许多个变量同时赋值
x = 10              #整数
y = 3.14            #浮点数
name = 'Alice'      #字符串
is_active = True    #布尔值

#多变量赋值
a,b,c = 1, 2, "three"

print(type(x))
print(type(y))
print(type(name))
print(type(is_active))
'''

'''
#bool类型的值和类型
a = True
b = False
print(type(a))
print(type(b))

#bool类型的整数表现
print(int(True))
print(int(False))

#使用bool进行函数转换
print(bool(0))                              #False
print(bool(42))                             #True
print(bool(''))                             #False
print(bool('hello world'))                  #True
print(bool([]))                             #False
print(bool([1, 2, 3]))                      #True

#bool类型逻辑运算
print(True and False)                       #False
print(True or False)                        #True
print(not True)                             #False

#bool类型比较运算
print(5 > 3)                                #True
print(2 == 2)                               #True
print(7 < 5)                                #False

#bool类型在控制流中的应用
if True:
    print("This will always print")
if not False:
    print("This will also always print")

x = 10
if x:
    print("x 是非零值，在布尔上下文中为True")
'''


#列表
my_list = ['abcd', 123, 2.23, 'hello', 70.2]
tiny_list = [123, 'hello']
print(my_list)                                  #打印所有列表：['abcd', 123, 2.23, 'hello', 70.2]
print(my_list[0])                               #打印第一个元素：abcd
print(my_list[1:3])                             #打印从第二个到第四个元素（不包含第四个元素）：[123, 2.23]
print(my_list[2:])                              #打印从第三个开始后的所有元素：[2.23, 'hello', 70.2]
print(my_list[1:4:2])                           #打印从第二个到第四个元素且每隔一个元素：[123, 'hello']
print(my_list[::-1])                            #打印列表的逆向读取：[70.2, 'hello', 2.23, 123, 'abcd']
print(tiny_list * 2)                            #打印列表的重复：[123, 'hello', 123, 'hello']
print(my_list + tiny_list)                      #打印列表的拼接：['abcd', 123, 2.23, 'hello', 70.2, 123, 'hello']

def reverseWords(input):
    inputWords = input.split(" ")
    # inputWords[-1::-1] 三个参数说明：
    # 第一个参数 -1 表示从最后一个元素开始
    # 第二个参数为空，表示移动到列表开头
    # 第三个参数 -1 表示逆向步进（每次向左移动一个位置）
    inputWords = inputWords[-1::-1]

    #重新用空格拼接单词
    output = " ".join(inputWords)
    return output

if __name__ == '__main__':
    input = "hello to world"
    rw = reverseWords(input)
    print(rw)


'''
#元组（tuple）与列表类似，不同之处在于元组的元素不能修改。元组写在小括号 () 里，元素之间用逗号隔开
my_tuple = ('abcd', 786, 2.23, 'hello', 70.2)
tiny_tuple = (123, 'hello')

print(my_tuple)                                        #输出完整元组
print(my_tuple[0])                                     #输出第一个元素：abcd
print(my_tuple[1:3])                                   #输出从第二个到第四个元素（不包含第四个元素）：(786, 2.23)
print(my_tuple[2:])                                    #输出从第三个开始后的所有元素：(2.23, 'hello', 70.2)
print(my_tuple[1:4:2])                                 #输出从第二个到第四个元素且每隔一个元素：(786, 'hello')
print(my_tuple[::-1])                                  #输出元组的逆向读取：(70.2, 'hello', 2.23, 786, 'abcd')
print(tiny_tuple * 2)                                  #打印元组的重复：(123, 'hello', 123, 'hello')
print(my_tuple + tiny_tuple)                           #打印元组的拼接：('abcd', 786, 2.23, 'hello', 70.2, 123, 'hello')
tiny_tuple[0] = 10                                     #元组的元素不能修改，会报错：'tuple' object does not support item assignment
'''

'''
#set(集合)
sites = {'google', 'baidu', 'baidu', 'jd', 'sina', 'qq'}
print(sites)                                        #输出集合（无序，重复元素会被自动过滤）

#成员测试
if 'google' in sites:
    print('google 在集合中')
else:
    print('google 不在集合中')

#set可以进行集合运算
a = set('abracadabra')
b= set('alacazam')

print(a)                                           #输出集合a, a的元素唯一且无序
print(a - b)                                        #a和b的差集
print(a | b)                                        #a和b的并集
print(a & b)                                        #a和b的交集
print(a ^ b)                                        #a和b的称差集，即a或b中的元素，但不是同时在a和b中的元素
'''

'''
#Dictionary(字典) 字典是一种映射类型，用 {} 标识，它是一个 键(key) : 值(value) 的集合。键(key) 必须使用不可变类型，且在同一个字典中键必须是唯一的。
my_dict = {}
my_dict['name'] = '张三'
my_dict['age'] = 20

tiny_dict = {'name': '李四', 'age': 25}
print(my_dict['name'])                                 #输出键为'name'的值：张三    
print(my_dict['age'])                                  #输出键为'age'的值：20
print(tiny_dict)                                       #输出完整的字典：{'name': '李四', 'age': 25}
print(tiny_dict.keys())                                #输出所有键：dict_keys(['name', 'age'])
print(tiny_dict.values())                              #输出所有值：dict_values(['李四', 25])
'''

'''
#bytes类型，bytes 类型表示的是不可变的二进制序列（byte sequence）
# 与字符串类型不同的是，bytes 类型中的元素是整数值（0 到 255 之间的整数），而不是 Unicode 字符
x = b'hello'                             #使用b前缀创建bytes对象
print(x)                                 #b'hello'
print(type(x))                           #<class 'bytes'>
print(x[0])                              #104，bytes对象的第一个元素是整数值，对应ASCII码表中的'h'
x = bytes("world", encoding="utf-8")     #使用bytes()函数创建bytes对象
print(x)                                 #b'world'
y = x[1:3]
z = x + b'!'                             #bytes对象的拼接得到b'world!'，注意：b'!'是一个bytes对象，不是字符串
print(y)                                 #b'or'
print(z)                                 #b'world!'
if x[0] == ord("w"):
    print("第一个元素是'w'")
'''