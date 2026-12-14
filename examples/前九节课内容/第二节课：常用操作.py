'''
如果当前项目没有默认进虚拟环境（.venv）
在终端执行： .\.venv\Scripts\activate

python的语法

语
1、没有结束符，一行只能写一个表达式
2、同级代码要左端对齐
3、变量定义自由，对类型没有严格限制

注释：
1、单行：# 快捷键ctrl+/
2、多行：'''  '''   """  """

输出：
print(‘要输出的内容’,end="\n") 默认独占一行，end=只对当前print()
print(‘要输出的内容’，‘要输出的内容’，‘要输出的内容’，‘要输出的内容’)

变量的作用域：由外向内

运算符：
加 减 乘 除 整除 取余 绝对值 幂

整除：// 5//3=1    
取余：%  5%3=2
幂： **  5*2  5**2

取一个百位数，个位+十位+百位==10

100-1000

个位：个位%10
十位：十位//10%10
百位：百位//100%10

逻辑运算符：
与：and
或：or
否定 not 

输入:input('提示词') 默认的类型是字符串类型

类型转换：
int(）
float()
str()

'''
# a = int( input('请输入一个数：') )
# b = int(input('请输入一个数：'))
#
# c = a+b
# print('a+b=',c)

# 变量赋值 默认是支持分号为结束符，但不建议这么用
# a = 1; b = 2;
# print(a,b)
#用逗号对变量进行同时赋值
# a,b =1,2
# print(a)
# print(b)

# split() 分割函数
# a,b = input("请输入一个值，用空隔开").split(' ')

# map(int,input().split())
# a,b = map(int,input("请输入一个值，用空隔开:").split(' '))
# c = a + b
# print(c)

#字符串拼接,输出格式，输出格式化
#用+或者,号，用逗号输出中间会出现空格
# a = 'hello'
# b = 'world'
# print(a+b)
# print(a,b)
# # 输出格式化
# print('ni hao %s %s'%(a,b))
# print('ni hao {} {}'.format(a,b))
# print(f'ni hao {a} {b}')
# print('要输出的内容'*n)

# if 语句
# a = int(input('请输入一个数'))
# b = 1
# if a>5 :
#     print('大于5')
#     a = a+1
#     b = a+1
# c=a+b
# 空判断
# break continue
# pass 占位符
# if a<1:
#     pass
# d=a+b
# 判断嵌套 if() {     }
# if a>1:
#     if b<2:
#         c=a=6
#     a=a+1

# 可以拿字符串当列表用。
# text = '中华人民共和国'
# for i in text:
#     print(i,end=' ')
#
# # 可以直接对字符串进行拆分
# text = '中,华,人,民,共,和,国'.split(',')
# print(text)

# range() 生成指定的列表值 [1,2,3,4,6]
# range([开始值],结束值,[步长]) 生成由开始值（0）到结束值前一位（不包含结束值）的列表
# range(10) [0,1,2,3,4,5,6,7,8,9]
# for  i in range(10):
#     print('*'*i)

# 在100-1000取出所有所有个位+十位+百位=10的数
for i in range(100,1001):
    a = i%10
    b = i//10%10
    c = i//100%10
    if a+b+c==10:
        print(i,end=' ')


#你需要完成以下代码，帮助收银员完成计算商品总价；然后收银员开始将商品信息录入收银机，最后完成购物
# -*-coding:utf-8-*-
price1=input('酸菜方便面：')
price2=input('牛肉干：')
price3=input('卫生纸：')
price4=input('篮球：')
pay=float(input('支付金额：'))
price_total=float(price1)+float(price2)+float(price3)+float(price4)
crash = pay-price_total
print('您本次购物实际消费：%d元;收您：%d元，\
退您：%d元。' %(price_total,pay,crash))
# print(f'您本次购物实际消费：{price_total}元;收您：{pay,crash}元，退您：%d元。')
print('收银总计为：%d元。' %price_total)
print('收银员：')

# -*-coding:utf-8-*-
# 针对python2中文乱码做的编码设置
# python里面单行的字符串是不能换行，要么用\分割，要么'''  """
a = '针对python2中文乱码做的编码设置 \
     针对python2中文乱码做的编码设置针对python2中文 \
      乱码做的编码设置针对python2中文乱码做的编码设置'
a =''' 针对python2中文乱码做的编码设置
  针对python2中文乱码做的编码设置
  针对python2中文乱码做的编码设置
  针对python2中文乱码做的编码设置'''
