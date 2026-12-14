# 异常捕获
# 检测代码是否能够正常运行，当运行时遇到突发情况可以做相关处理
'''
try:
    # 要执行的代码
except [获取系统的错误提示] as 别名 :
    【输出错误提示别名变量】
    # 当出现问题时，执行这里的代码

try except else
try except finally
try except else finally
'''
# try:
#     # 除数为零的时候，系统会报错
#     a = 1/0
# except ZeroDivisionError as e:
#     print(e)
#     print('错误')
# finally:
#     print('finally')

# 文件读写
# 读取打开文件
# 相对路径：
# ../ 表示上级
# / 表示的是根目录
# ./ 指同级目录，大多数时候是可以忽略
# 1、open([文件地址/]文件,权限,encoding=编码)
'''
文件读取权限：
r:只读，如果打开的文件不存在，则抱错。
w:可写，以写入的方式打开文件，会覆盖原有内容，如果打开的文件不存，则会新建文件。
a:追加，以写入的方打开文件，会在内容末尾追加写入的，如果打开的文件不存，则会新建文件。
r+:打开一个文件，用于读写。
b:二进制模式， rb wb。
wb: 爬虫在获取网络图片的时候，可以通过wb形式将图片保存到本地。
例如：
import requests
url = "图片的URL地址"
response = requests.get(url)
with open("保存的文件名.jpg", "wb") as file:  # 以二进制形式写入文件
    file.write(response.content)
'''
'''
编码：encoding=编码格式
格式：UTF-8、GBK
由于python的版本不同，以及操作系统不同，读写文件时，中文会出现乱码
根据实际情况去调整编码。
'''
# # 创建一个打开文件的对象
# f = open('demo.txt','r',encoding='utf-8')

'''
读取：
f.read() 将文件中的内容一次性读取出来.
f.readlines() 将文件中的内容一次性读取出来，将读取结果以列表形式显示。
缺点：读取大文件的时候，特别耗资源。

f.readline() 将文件中的内容一次读取一行。
优点：读取速度快。
缺点：会多执行IO操作，比较消耗资源。

'''
# 关闭文件
# f.close() # 读取完文件要及时关闭，因为读取时的时候，文件会被锁死。

# 写入文件，权限一般用w、w+、a、a+
# f = open('demo1.txt','w',encoding='utf-8')
# f.write('内容\n') #一次性写入
# f.writelines(['这是第一行\n','这是第二行\n']) # 多行写入
# f.close() # 关闭文件

# 如何避免文件被锁死
# 1、try
# try:
#     f = open('demo1.txt', 'w', encoding='utf-8')
#     f.write('内容\n')  # 一次性写入
#     f.writelines(['这是第一行\n', '这是第二行\n'])  # 多行写入
# except:
#     print('文件打不开或不存在')
# finally:
#     f.close()
# 2、with open()  无论文件是否报错，会自动关闭文件
# 如何向CSV文件中写入中文。
# CSV：是一种数据类型格式文件，数据是以,逗号作为区别
# 张三,李四 张三会独占一列，李四一列
# CSV通用于编辑EXCEL。
with open('test1.csv','r',encoding='GBK',newline='') as f:
    for i in f.readlines():
        i.replace('\n','')
        print(i)

# logging 日志库(系统自带的)
# 是用于提交和记录项目开发中需要记录的日志。
# import logging
#
# '''
# 日志级别：六个级别：
# NOTSET
# DEBUG
# INFO
# WARNING（默认）
# ERROR
# CRITICAL
# '''
# # 日志库的配置信息
# logging.basicConfig(
#     # 日志级别，用面用的是大写字母
#     level=logging.DEBUG,
#     # filename='demo.log',
#     # # 编码格式
#     # encoding='utf-8',
#
#     # 格式化===常用参数
#     # asctime 时间
#     # levelname 等级
#     # message 输出信息
#     # lineno 日志序号
#     # 格式化：%(参数)s
#     format='%(lineno)s | %(levelname)s | %(message)s | %(asctime)s  '
# )
#
# # logging.debug('这是一条debug信息')
# # logging.info('这是一条info消息')
# # logging.warning('这是一条warning信息')
# # logging.error('这是一条error信息')
# # logging.critical('这是一条critial信息')
#
# name = '张三'
# age = 18
#
# logging.warning(f'姓名：{name}，性别：{age}')

