'''
循环语句：
1、for
for 自定义的变量 in 数组类型的变量：
    循环体的代码

range([开始值=0，]结束值[，步长=1]) 生成指定长度的列表类型的数据，

range(1,10,2)

1-100 偶数 range(2,101,2)

for i in [1,2,3,4]:


2、while
while 条件:
    循环体代码

while 循环的循环体内要有对条件进行限制表达式

写死循环


数值型：
1、整型 int
2、浮点型：float
3、布尔类型 True False

while True:
    死循环

控制语句：
break
continue
pass 占位


判断：
if 条件 :
    判断体代码
else:
    判断体代码
elif 条件：
    判断体代码
'''

# #按条件赋值可以写在一行
# a = 5
# if a>0:
#     a = a+1
# else:
#     a = a-1
#
# # 变量 = 表达式|值【if条件成立】 if 条件 else 表达式2|值 【if条件不成立】
# a = a+1 if a>0 else a-1

# 关系运算符 and or
# 判断闰年
# 1、能被4整除，但是不能被100整除 and
# 2、能被400整除
# 条件1 or 条件2
# y = int(input('请输入一个年代：'))
# if y%4==0 and y%100!=0 or y%400==0:
#     print('是闰年')
# else:
#     print('不是闰年')

# 取1-100之间的偶数
# for i in range(2,101,2):
#     print(i,end=' ')
#
# a = 1
# while a<=100:
#     if a%2==0:
#         print(a)
#     a=a+1
#
# # 取1-100之间的奇数
# for i in range(1,101,2):
#     print(i,end=' ')
#
# a = 0
# while a<=100:
#     a = a+1
#     if a%2==0:
#         continue
#     print(a,end=' ')
'''
python的数据类型
1、数值型
2、字符串
3、列表：[]
4、元组：()
5、字典：{num：1,age:2}
6、集合：｛aa,bb,cc｝
'''

'''
字符串：
字符串和字符串拼接：
+号：  'aa'+'bb'='aabb'
,号： print('aa','bb')
*号： 字符串乘积  ‘hello*5’

字符串和变量：
print('hello world {}'.format('tom'))
'''
# a = 'jerry'
# print('hello world {}'.format('tom'))
# print('hello world %s'%(a))
# print(f'hello world {a}')

'''
转义字符：
通过 \加上指定符号，能实现一些功能。
'''
# print("num=10\nstr='hello'")  # \n为换行符
# print("hello\\nworld")  # \\为\将\转义
# print('str1=\'hello\'')  # \'转义单引号
# print("str2=\"world\"")  # \"转义双引号

# print('\n')  == print()
# 拆分字符串
# a = 'Hello World'
# print(a)
# 查找字符串 find('要搜索的值'[,开始值][,结束值|不包含结束值]) 查找第一个符合条件的索引
# print(a.find('world'))
# 检查字符串
# 1、橙果字符串是否[都是]数字
# print('123'.isdigit())
# print(a.isdigit())

# while True:
#     num = input('请输入一个偶数：')
#     if not num.isdigit():
#         print('格式错误')
#     else:
#         num = int(num)
#         if num%2==0:
#             print('偶数')
#         else:
#             print('奇数')
#         break

# 检查字符串是否都是字母
# print(a.isalpha())
# 英文转大小写
# print(a.upper()) # 转大写
# print(a.lower()) # 转小写
#
# # 字符串替换 replace(已有的值，要替换的值，数量)
# print(a.replace('l','n',1))




# 引入一个随机库
import random
# 猜数字的游戏

'''
在指定的数字区间取内随机取数，
random.randint(开始值，结束值) 包含开始值和结束值
'''

sysnum = random.randint(1,10)

life = 6

print('游戏开始，系统在1-10取个数')

# 定义一个死循环
while True:
    # 获取用户的输入值，需要转成int
    num = input('请输入您要猜的数：')

    # 游戏开始，生命值减1
    life = life - 1

    if num.isdigit():
        num = int(num)
    else:
        print('格式错误')
        print('剩余生命值：', life)
        continue

    if num > sysnum:
        print('猜大了')
        print('剩余生命值：',life)

    if num < sysnum:
        print('猜小了')
        print('剩余生命值：', life)

    if num == sysnum:
        print('猜对了，系统的数字是：', sysnum)
        break

    if life==0:
        print('机会用完，游戏结束')
        break