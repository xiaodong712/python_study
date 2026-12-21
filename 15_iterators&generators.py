#python3
'''
#迭代器
list = [1, 2, 3, 4]
it = iter(list)                     #创建迭代器对象
print(next(it))                     #获取迭代器对象的下一个元素 
print(next(it))

#迭代器对象可以使用for循环遍历
list = [1, 2, 3, 4]
it = iter(list)                     #创建迭代器对象
for x in it:
    print(x, end=" ")

#也可以使用next()函数
import sys
list = [1, 2, 3, 4]
it = iter(list)                     #创建迭代器对象
while True:
    try:
        print(next(it), end=" ")
    except StopIteration:
        sys.exit()

#创建一个迭代器
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self
    def __next__(self):
        x = self.a
        self.a += 1
        return x
myclass = MyNumbers()
myiter = iter(myclass)
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))

#StopIteration 用于标识迭代的完成
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self
    def __next__(self):
       if self.a <= 20:
        x = self.a
        self.a += 1
        return x
       else:
            raise StopIteration

myclass = MyNumbers()
myiter = iter(myclass)

for x in myiter:
    print(x, end=" ")
    
#生成器 使用了 yield 的函数被称为生成器（generator）
#yield 是一个关键字，用于定义生成器函数，生成器函数是一种特殊的函数，可以在迭代过程中逐步产生值，而不是一次性返回所有结果
def countdown(n):
    while n > 0:
        yield n         #把 n 的当前值"产出"给调用者，同时暂停函数的执行，保存当前的状态, 之后每次调用 next() 才真正往下执行
        n -= 1

#创建生成器对象
generator = countdown(5)

#通过迭代器生成器获取值
print(next(generator))          #输出5
print(next(generator))          #输出4
print(next(generator))          #输出3

#使用for循环迭代生成器
for value in generator:
    print(value, end=" ")       #输出2 1
'''

#使用yield实现菲波那契数列
import sys
def fibonacci(n):
    a, b, counter = 0, 1, 0
    while True:
        if counter > n:
            return
        yield a
        a, b = b, a + b
        counter += 1

f = fibonacci(10)                   #f是一个迭代器，由生成器返回生成
while True:
    try:
        print(next(f), end=" ")
    except StopIteration:
        sys.exit()
