'''
#1~100的和
n = 100
sum = 0
counter = 1
while counter <= n:
    sum += counter
    counter += 1
print("1到%d之和为: %d" %(n, sum))

#无限循环
var = 1
while var == 1:
    num = int(input("请输入一个整数: "))
    print("你输入的整数为:" , num)

print("goodbye")

#while循环使用else语句
count = 0
while count < 5:
    print(count, " 小于5")
    count = count + 1
else:
    print("count 大于或者等于5")

#简单语句组
flag = 1
while (flag): print("hello world")
print("goodbye")
'''

#for语句
sites = ["google", "baidu", "taobao"]
for site in sites:
    print(site)

#打印每个字符
for letter in "hello":
    print(letter)

#整数范围值可以配合range()函数使用
for numbers in range(1, 6):
    print(numbers)

#for...else语句
for x in range(6):
    print(x)
else:
    print("Finally finished!")

#break语句
sites = ["google", "baidu", "taobao"]
for site in sites:
    if site == "baidu":
        print("baidu!")
        break
    print("循环数据:" + site)
else:
    print("没有循环数据")
print("循环结束")

#continue语句
n = 5
while n > 0:
    n -= 1
    if n == 2:
        continue
    print(n)
print("循环结束")

for letter in "hello":
    if letter == "o":
        break
    print("当前字母为:" + letter)

var = 10
while var > 0:
    print('当前变量值为:', var)
    var -= 1
    if var == 5:
        break
print("循环结束")

for letter in "hello":
    if letter == "o":
        continue
    print("当前字母为:" + letter)

var = 10
while var > 0:
    var -= 1
    if var == 5:
        continue
    print("当前变量值为:", var)
print("循环结束")

#查询质数
for n in range(2, 10):
    for x in range(2, n):
        if (n % x) == 0:
            print(n, '等于', x, "*", n//x)
            break
    else:
        #循环中没有找到元素
        print(n, "是质数")

#pass语句
for letter in "hello":
    if letter == "l":
        pass
        print('执行pass块')
    print('当前字母为:' + letter)
 
print("循环结束")