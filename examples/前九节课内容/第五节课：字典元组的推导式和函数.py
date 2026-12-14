'''
字典的格式：
list1 = {
    'name':'张三',
    'sex':'男',
}

字曲的循环格式：
fpr k,v in 字典变量.items():
    print(k,v)
'''
#
# list1 = {
#     'name':'zhangsai',
#     'sex':'male',
# }
# print(list1)
# list2 = { k:v.upper() for k,v in list1.items() }
# print(list2)
#
# # 元组推导式：
# # 格式：(item for i in 列表变量【不能用元组】）
#
# list4 = list(range(10))
# bcd = (i*2 for i in list4)

# 推导式的作用：在项目开发中，一般用于生成多个对象来使用的。
# 比如在飞机大战的游戏中，需要用推导式来生成敌机。

'''
函数：
格式：
def 自定义变量名(参数):
    函数体代码
    [return 返回值]

要求：
必须先定义，后使用

php java


abc()


function abc(){
    
}
'''

# 定义函数
# def abc(a,b):
#
#     print( int(a)-int(b))

# 调用函数，直接传参
# abc(2,5)

# 传参时，可以指定传参的变量，不用按顺序
# abc(b=5,a=8)

# 定义函数时可以指定默认值
# 默认值一般都写在后面
# def demo(a,b=2,c=1):
#     print(a+b+c)
#
# demo(a=3,c=10)

# 不定长参数的函数
'''
元组类型的不定长参数，也可以称为：列表类型的不定长参数
*args 用于接收任意数量的参数
这些参数会打包成一个元组
*args 必须放在普通参数的最后
不定长参数是指参数名前面要加一个*，不用非用args

def func(*args):
    print(args)
'''
# def demo(*a):
#     for i in a:
#         print(i)
#
# demo(1,2,4,6,4)

# def demo2(a,b,*args):
#     print(a)
#     print(b)
#     print(args)
#
# demo2(1,2,2,3,5,6,8,3,45)

'''
数组类的：键和值
列表：只有值，没有键

字典：即有键，也有值

集合：只有键，没有值
abc ={'a','b','c'}

列表（元组）与字典的区别
列表里值，只有值，

'''

# 字典类型的不定长参数
'''
字典类型的不定长参数。
**kwargs 用于接收任意数量的参数
这些参数会打包成一个字典
不定长参数是指参数名前面要加一个**，不用非用kwargs

**kwargs 必须放在普通参数的最后
如果一个函数中同时接收元组类型和字典类型的不定长参数
需要把**kwargs放在*args的后面
'''
# def dicts(a,b,**dicts):
#     # 字典循环时一定要带上.items()
#     print('a',a)
#     print('b',b)
#     for k,v in dicts.items():
#         print(k,v)
#
# dicts(a=1,b=2,c='abc',d='bcd')

# 一个函数中同时接收元组类型和字典类型的不定长参数
# def dict2(*a,**b):
#     print('a',a)
#     print('b',b)
#
# dict2(1,2,4,5)
# dict2(a=2,b=3,c=4)
# dict2(1,2,4,5,a=2,b=3,c=4)

# 解包参数
# 列表类型的的解包传值
# def args_demo(a,b,c):
#     print('a=',a,'b=',b,'c=',c)
#
# list1 = [1,3,4]
#
# # 常规传值，通过索引
# args_demo(list1[0],list1[1],list1[2])
# # 解包传值
# args_demo(*list1)
# 将列表类型的变量传入函数中，前面加*表示将这个列表进行拆解
# args_demo(*list1) = args_demo(list1[0],list1[1],list1[2])

# 字典类型的解包传值
# def kwargs_demo(a,b,c):
#     print('a=',a,'b=',b,'c=',c)
#
# list1 = {
#     'a':1,
#     'b':2,
#     'c':3
# }
# # 将字典类型的变量传入函数中，前面加**表示将这个列表进行拆解
# # kwargs_demo(**list1) 等同于kwargs_demo(a=list1['a'],b=list1['b'],c=list1['c'])W
# kwargs_demo(**list1)

# 函数本身即可作为参数，也可作为返回值
# 函数调用可以分为直接调用和间接调用
# 直接调用
# def abc(a,b):
#     print(a,b)
#
# abc(1,2)
#
# # 间接调用
# def bcd(a,b):
#     return a+b
#
# c = bcd(1,2)
# print(c)
# print(bcd(1,2))

# 函数作为参数来使用
# def demo(a,b,c):
#     print( c(a,b) )
#
# def demo3(a,b,c):
#     print( c(a),c(b) )
#
# def demo2(a,b):
#     return a+b
#
# demo3(1,2,abs)
# demo(1,2,demo2)

# 函数作为返回值
# def father(a,b):
#     def son():
#         return a+b
#     # 子函数作为返回值，不用写括号
#     return son
#
# # a = son()  使用a的时候需要加括号
# a = father(1,2)
# print(a())

# 函数标注
# 只做提醒，不强制
# def abc(a:str,b:int):
#     print(a)
#     print(b)
#
# # 正常传值
# abc('a',5)
# # 非正常传值
# abc(1,2)

# 匿名函数 lambda
# def func(x):
#     return x*2

# 格式 对象名=lambda 参数 [,参数]: 表达式
# 常用于逻辑比较简单的函数定义
# a = lambda x:x*2
# print(a(4))
# b = lambda x,y: x-y if x>y else y-x
#
# print(b(8,10))
# print(b(20,5))

# 闭包
# 实现了函数的嵌套，子函数可以使用父函数的变量，实现函数复用的功能。
# 求一下2n+1,3n+5,4n+8，有几个或上百个场景要应用。

'''
对闭包的理解：
1、大函数套小函数，小函数可以调用大函数参数
2、小函数作为大函数的返回值进行输出，所以，小函数一般要有return
3、实现函数的复用。
'''

# 闭包写法
def father(a,b):
    def son(n):
        return a*n+b
    return son

# 调用方法：
# 1、定义一个对象，对来接收father函数，同时对a,b进行传值
# 2n+1
outer = father(2,1)
# outer(n) 相当于 2n+1
print( outer(5) )
# 3n+5
outer = father(3,5)
# outer(n) 相当于 2n+1
print( outer(5) )

# 闭包的应用场景
# 实现函数过滤的功能
# 当执行一个自定义函数的时候，需要经达一个嵌套函数来完成最终结果

# 写个过滤功能的闭包函数
def father(func):
    def son(*args,**kwargs):
        # 执行过滤功能
        print('这是过滤函数')
        # 通过return的方式，执行传入的参数
        return func(*args,**kwargs)
    return son

# 装饰器,可通@闭包函数，实现自定义函数自带过滤效果
@father
def abc(a,b,c):
    print('这是abc函数')
    print('a+b+c=',a+b+c)

# abc(1,2,5)

@father
def bcd(a,b,c):
    print('这是bcd函数')
    print('a*b*c=', a * b * c)

bcd(1,2,5)