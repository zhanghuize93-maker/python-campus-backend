'''
数据类型：
1、数值：整数、浮点型
2、字符串
3、列表：
格式：[值，值，值] 值类型不限制
4、元组：
5、字典：
6、集合：
'''

# list = [1,2,4,5,6,'a','b','c',[1,2,3]] 值类型不限制

# for i in range(10): [0-9]

# list = list(range(20))
# print(list)

# 列表取值：索引 从0开始
# 向列表的尾部添加值
# append() 向列表的尾部添加数据
# list.append(10)
# print(list)
# exend() 向列表的尾部添加一个值（可以列表或其他类型数据）
# list.append([2,3,4])
# print(list)
# list.extend([2,3,4])
# #exend() 将可以迭达（循环遍历）的对象里面的第一个元素，逐个加入到指定列表。
# print(list)

#插入
# insert(索引,要插入的值)
# list.insert(1,'a')
# print(list)

# 删除

# remove(列表中存在的值) 删除列表中第一个符合条件的值的元素
# list.extend([2,3,2,5])
# print(list)
# list.remove(2)
# print(list)
# list.remove(2)
# print(list)

# # pop(索引)
# list.pop(1)
# print(list)
# # pop() 不指定索引的情况，默认删除最后一个
# list.pop()
# print(list)

# del list[索引]
# del list[1]
# print(list)
# # del 可以删除列表变量
# del list
# print(list)

#clear() 清空列表的值，列表变量仍然存在
# list.clear()
# print(list)

'''
切片法：通过切片表示法通过索引用来从列表中获取指定量的数据
格式：list[开始索引值:结束索引值(不包含):步长（默认值是1）] 表示从指定的【开始索引值】到【结束索引值-1】，每隔【步长】个数进获取、
开始索引、结束索引、步长都取负数
'''
# print(list)
# print(list[1:5]) #从第二个开始取，取索引值4
# print(list[2:])  #从第三个开始取，取到最后
# print(list[:5]) #从开始取到索引4
# print(list[2:15:2])
# print(list[::2])
# #负值
# print(list[-5:]) # 开始索引可以取负值，最大值是-1
# print(list[-5:-3]) # 结束值索引无论正负都取不到
# print(list[-5:-10:-1]) # 当三个值都为负值，相当于倒序
# print(list[-1::-1]) # 当步长为负值的时候，属于倒序

# 可以拿字符串当列表用，可以使用切片法
# 从身份证中提取出生日期
# sfz = '230306198812258221'
# print(sfz[6:14])

# 排序：升序、降序
# list1 = [2,4,6,2,7,4,1]
# print(list1)
# # sort() 做升序，将原来列表进行了重组，改不回来了
# list1.sort()
# print(list1)
# # 倒序
# list1.sort(reverse=True)
# print(list1)
# 反向 将原来的序列进行倒置，并不是排序
# 类似于list1[-1::-1]
# list1.reverse()
# print( list1 )
# =========================================
# # 列表的复制
# list1 = [1,4,5,6,[1,4]]
# print(list1)
#
# # 直接赋值，属于对象引用
# # list2的值会受list1里面的变化而影响
# # list2 = list1
# #
# # list1[0] = 10
#
# # 浅拷贝：拷贝对象，但是不会拷贝对象中子对象
# list2= list1.copy()
# #
# # list1[0] =2
# # list1[4][0] = 2
#
# # 深拷贝：完全拷贝对象以及子对象
# import copy
# list3 = copy.deepcopy(list1)
#
# list1[0] =2
# list1[4][0] = 2
#
# print(list1)
# print(list2)
# print(list3)
# ==============================================

# 字符串和列表之间转换
# str1 = 'hello world'
# print( list(str1) )
# # 列表转字符串,列表中的值必须是字符串才能转成字符串,join()
# list1 = ['a','b','c','d']
# print( ','.join(list1) )
# # jieba分词库 可以将文章中词语提取出来，存成一个列表格式，然后转成字符串，存到数据库的字段中。
# print('-'.join(str1))

# 序列函数
# len() 长度
# str1 = 'hello world'
# print(len(str1))
# # max() min() list1 = [1,4,5,6]
# # count('值') 元素出现次数
# # index('值',开始索引，结束索引)
# print(str1.count('o'))
# print(str1.index('o'))
# print(str1.index('o',5,8))

# 元组 tuple()
# 元组和列表功能类型，区别是元组一旦定义就无法修改，
# 类型于常量。
# 元组的格式：(值，值，值) 值类型不限制
# tuple1 = (1,2,3)
# for  i in tuple1:
#     print(i)
#
# print(tuple1)

# 字典
# 格式：{'键'：值,'键'：值,'键'：值,'键'：值} 值的类型不限，键必须都加引号
# 字典中键的引号尽量统一 错误示范：{'name':'abc',"age":180}
# 键：不能重复 错误示范：：{'name':'abc','name':'abc'}，值可以重复 ｛'name':'abc'，'family':'abc'｝
# 字典里的值是没有顺序的
dict1 = {
    "name":"张三",
    "age":18,
    "sex":"男",
}

# print(dict1)
# print(dict1['name'])
# dict1['name'] ='李四'

# 通过get()获取字典中的值，如果不存在，返回NONE
# print(dict1.get('aaa'))
# 如果通过键值直接取值，如果不存，则报错
# print(dict1['aaa']) # 报错

# 输出字典中的所有信息
# print(dict1)
# # 输出字典的键
# print(dict1.keys())
# # 输出字典中的值
# print(dict1.values())

# for 循环
# 默认是输出字典键。
# for i in dict1:
#     print(i)

# 循环输出键和值
# for k,v in dict1.items():
#     print('k=',k,'v=',v)

# # 赋值【添加】
# dict1['age'] = 20
# print(dict1)
# dict1['weight'] = 200
# print(dict1)
# # 删除
# del dict1['weight']
# print(dict1)
# # 更新 同时对多个键进行修改和添加
# dict1.update({'age':25,'weight':200})
# print(dict1)

# 列表的推导式：通过对指定的列表值进行循环判断处理可以看新的列表
list1 = list(range(20))
print(list1)

# 格式：
# 基础格式：
# 新变量 = [ i的表达式  for i in 老变量  ]
# 例子：
# list3 = [ item*2  for item in list1  ]
# print(list3)

# 带前置判断
# 新变量 = [ 成立后的值 if 条件成立 else 不成立的值  for i in 老变量  ]
# 例子：
# list4 = [ '偶数' if i%2==0 else '奇数'  for i in list1]
# print(list4)

# 带后置判断
# 新变量 = [ i  for i in 老变量 if 条件成立  ]
# 在列表值，先通过后置判断进行筛选条件成立的值，组成新的列表
# list2 = [ i  for i in list1 if i %2==0]
# print(list2)

# 总结：
# 后置判断是指对原数据先进行筛选，再重新组合。
# 前置判断是先组成新组合，然后再筛选。

# 综合应用：
# list5 = [ i if i%3==0 else '否' for i in list1 if i%2==0]
# print(list5)
