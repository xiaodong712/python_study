#列表推导式
#语法：[表达式 for 变量 in 列表]
#或者[表达式 for 变量 in 列表 if 条件]
names = ['Bob', 'Alice', 'Charlie', 'David', 'Eve', 'Frank']
new_names = [name.upper() for name in names if len(name) > 3]
print(new_names)

#计算30以内可以被3整除的数
multiples = [i for i in range(30) if i % 3 == 0]
print(multiples)

#字典推导式
#{ key_expr: value_expr for value in collection }
#或
#{ key_expr: value_expr for value in collection if condition }
list_demo = ['Google', 'Taobao', 'Baidu']
#将列表中的每个元素作为键，元素的长度作为值，组成键值对
new_dict = {key:len(key) for key in list_demo}
print(new_dict)

#提供三个数字，以三个数字为键，三个数字的平方作为值来创建字典
dic = {x:x**2 for x in [2, 4, 6]}
print(dic)
print(type(dic))

#集合推导式
#计算1, 2, 3的平方数
set_new = {i**2 for i in [1, 2, 3]}
print(set_new)
print(type(set_new))

#判断不是字母abc的字母并输出
a = {x for x in 'abcdefghijklmnopqrstuvwxyz' if x not in 'abc'}
print(a)
print(type(a))

#元组推导式
a = (x for x in range(1, 10))
print(a)                            #返回的是生成器对象
print(tuple(a))                     #使用tuple()函数将生成器对象转换为元组
