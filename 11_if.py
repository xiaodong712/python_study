'''
var1 = 100
if var1:
    print("1 - if 表达式条件为 True")
    print(var1)

var2 = 0
if var2:
    print("2 - if 表达式条件为 True")
    print(var2)

print("程序结束")

age = int(input("请输入年龄: "))
print("")
if age < 0:
    print("年龄不能小于0")
elif age == 1:
    print("你是婴儿")
elif age == 2:
    print("你是儿童")
elif age > 2:
    human = 22 + (age - 2) * 5
    print("对应人类年龄:", human)

input("请任意键结束")

#猜数字
numbers = 7
guess = -15
print("猜数字")
while guess != numbers:
    guess = int(input("请输入你猜的数字: "))
    if guess == numbers:
        print("恭喜你猜对了")
        break
    elif guess < numbers:
        print("你猜的数字小了")
        continue
    else:
        print("你猜的数字大了")
        continue


#if嵌套
num = int(input("请输入一个整数: "))
if num % 2 == 0:
    if num % 3 == 0:
        print("你输入的数字可以整除2和3")
    else:
        print("你输入的数字可以整除2,但不能整除3")
else:
    if num % 3 == 0:
        print("你输入的数字不能整除2,但可以整除3")
    else:
        print("你输入的数字不能整除2,也不能整除3")
'''

#match...case
def http_error(status):
    match status:
        case 400:
            return "Bad Request"
        case 404:
            return "Not Found"
        case 418:
            return "I'm a teapot"
        case _:
            return "Something's wrong with the internet"
print(http_error(400))
print(http_error(404))
print(http_error(418))
print(http_error(500))

#一个case也可以设置多个匹配条件, 条件用 | 隔开
def check_permission(status):
    match status:
        case 200:
            return "OK - 请求成功"
        case 301 | 302:
            return "Redirect - 重定向"
        case 401 | 403 | 404:
            return "Not allowed - 无权限或未找到"
        case 500 | 502 | 503:
            return "Server error - 服务器错误"
        case _:
            return "Unknown status - 未知状态码"
        
for code in [200, 301, 403, 500, 418]:
    print(f"状态码{code}: {check_permission(code)}")