'''
#创建集合
#使用大括号创建集合
set1 = {1, 2, 3, 4, 5}
#使用set()函数创建集合
set2 = set([4, 5, 6, 7, 8])
#从字符串创建集合
set3 = set("hello")
print(sorted(set1))
print(sorted(set2))
print(sorted(set3))

#创建空集合，必须使用set()函数，不能使用大括号{}创建，因为大括号{}表示空字典，而不是空集合。
emptySet = set()
emptyDict = {}
print(type(emptySet))
print(type(emptyDict))

#集合自动去重
numbers = {4, 1, 33, 4, 5, 15, 2, 1, 3}
unique_numbers = set(numbers)
print(sorted(unique_numbers))

#集合运算
a = {1, 2, 3 ,4}
b = {3, 4, 5, 6}

print("并集:", sorted(a | b))
print("交集:", sorted(a & b))
print("差集:", sorted(a - b))
print("对称差集:", sorted(a ^ b))

#集合推导式
squares = {x**2 for x in range(1, 6)}
print(sorted(squares))
#过滤字符串中的指定字符
letters = {
    x for x in "abracadabra" 
    if x not in "abc"
}
print(sorted(letters))

#集合的基本操作
#添加元素
thisSet = {"Google", "Apple", "Taobao"}
thisSet.add("Baidu")
thisSet.add("Google")
print(sorted(thisSet))

#一次添加多个元素，可以使用update()方法
thisSet = {1, 2, 3}
#添加列表中的元素
thisSet.update([4, 5])
#同时添加多个可迭代对象中的元素
thisSet.update((6, 7), (8, 9))
print(sorted(thisSet))

#如果向update()传入字典, 添加的是字典的键, 而不是值
s = {1, 2}
s.update({"a": 10, "b": 20})
print(sorted(s, key = str))
#添加字典的值可以使用dict.values()方法
s = {1, 2}
add_dict = {"a": 10, "b": 20}
s.update(add_dict.values())
print(sorted(s))

#移除元素      
# remove方法        语法格式：s.remove(x)
this_set = {"Google", "Apple", "Taobao"}
this_set.remove("Apple")
print(sorted(this_set))
#this_set.remove("Baidu")                            #KeyError: 'Baidu'
#discard()方法同样删除指定元素, 如果元素不存在,不会抛出异常     语法格式：s.discard(x)
this_set.discard("Baidu")
print(sorted(this_set))


#pop方法        语法格式：s.pop()
this_set = {"Google", "Apple", "Taobao"}
removed = this_set.pop()
print("移除的元素属于原集合:", removed in {"Google", "Apple", "Taobao"})
print("剩余元素个数:", len(this_set))

#计算集合元素的个数    语法格式：len(s)
this_set = {"Google", "Apple", "Taobao"}
print("集合元素个数:", len(this_set))
this_set.add("Baidu")
print("集合元素个数:", len(this_set))

#清空集合        语法格式：s.clear()
this_set = {"Google", "Apple", "Taobao"}
this_set.clear()
print(this_set)
print(len(this_set))

#判断元素是否在集合中
this_set = {"Google", "Apple", "Taobao"}
print("Google" in this_set)
print("Baidu" in this_set)
print("Baidu" not in this_set)
'''

#判断子集、超集、等价集、交集、并集、差集、对称差集
a = {1, 2}
b = {1, 2, 3, 4}
c = {5, 6}
print(a.issubset(b))
print(b.issuperset(a))
print(a.isdisjoint(c))

print(a <= b)                  #子集
print(a < b)                   #真子集
print(b >= a)                  #超集

#不可变集合frozenset
a = frozenset({1, 2, 3, 3})
print(sorted(a))
print(type(a))
#forzenset支持集合运算
b = frozenset([3, 4, 5])
print(sorted(a | b))
print(sorted(a & b))

#由于frozenset本身可作为哈希对象使用，因此可以作为其他集合的元素。
nested_set = {
    frozenset({1, 2}),
    frozenset({3, 4})
}
print(len(nested_set))


