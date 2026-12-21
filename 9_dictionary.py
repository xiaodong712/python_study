'''
#使用大括号创建空字典
emptyDict = {}

#打印字典
print(emptyDict)
#查看字典的数量
print("Length:", len(emptyDict))
#查看类型
print(type(emptyDict))

#使用内建函数创建字典
emptyDict = dict()
#打印字典
print(emptyDict)
#查看字典的数量
print("Length:", len(emptyDict))
#查看类型
print(type(emptyDict))

#访问字典里的值
tinyDict = {'name': 'Google', 'code': 4007, 'dept': 'Sales'}
print("tinyDict['name']: ", tinyDict['name'])
print("tinyDict['code']: ", tinyDict['code'])
print("tinyDict['dept']: ", tinyDict['dept'])

#修改字典
tinyDict = {'name': 'Google', 'code': 4007, 'dept': 'Sales'}
tinyDict['name'] = 'Taobao'
tinyDict['dept'] = 'Marketing'
print("tinyDict['name']: ", tinyDict['name'])
print("tinyDict['dept']: ", tinyDict['dept'])

#删除字典元素
tinyDict = {'name': 'Google', 'code': 4007, 'dept': 'Sales'}
#del tinyDict['code']                    #删除code键
#tinyDict.clear()                        #清空字典              
#del tinyDict                            #删除字典   
print("tinyDict[name]:", tinyDict['name'])
print("tinyDict[dept]:", tinyDict['dept'])
'''

#字典的特性
#不允许同一个键出现两次。创建时如果同一个键被赋值两次，后一个值会被记住
tinyDict = {'name': 'Google', 'code': 4007, 'name': 'Sales'}
print("tinyDict[name]:", tinyDict['name'])

#键必须是不可变类型，如字符串、数字、元组等。值可以是任意类型，包括字典、列表、元组等。
tinyDict = {['name']: 'Google', 'code': 4007, 'dept': 'Sales'}
print("tinyDict['name']:", tinyDict['name'])                #TypeError: unhashable type: 'list'
