import logging

#日志库，常用的四种组件

# 记录器
# 创建日志对象
# logger = logging.getLogger(__name__)
# __name__ = root
applog = logging.getLogger('dq.zz.applog')

# 设置记录器级别
applog.setLevel(logging.DEBUG)

# 格式化器
# 与处理器进行绑定，将处理器要应用日志进行格式化输出

# 格式化===常用参数
# asctime 时间
# levelname 等级
# message 输出信息
# lineno 日志序号
# 格式化：%(参数)s
format='%(lineno)s - %(levelname)s - %(message)s - %(asctime)s  '

formatter = logging.Formatter(format)

# 处理器
# 常用的处理器
# StreamHandler 流式处理器，在控制台输出日志信息，一般于提醒和警告用户。
consoleHandler = logging.StreamHandler()
consoleHandler.setLevel(logging.DEBUG)

# consoleHandler.setFormatter(formatter)

# FileHandler 文件处理器，将日志保存到文件中，只能保存成一个文件。
# fileHandler = logging.FileHandler(
#     filename='applog.log',mode='a',encoding='UTF-8'
# )
# fileHandler.setLevel(logging.INFO)


# RotatingFileHandler 多文件日志处理器，可以按指定方式生成多个文件。
# from logging.handlers import RotatingFileHandler *******
# MoreFileHandler = RotatingFileHandler(
#     filename='applog.log',
#     # 每5兆存一个文件
#     maxBytes=5*1024*1024,
#     # 保留最近的5个日志文件
#     backupCount=5，
#     encoding='UTF-8'
# )

# TimedRotatingFileHandler 多日志按时间划分。
from logging.handlers import TimedRotatingFileHandler
MoreTimeHandler = TimedRotatingFileHandler(
    filename='applog.log',
    # 设置日志的保存频率单位
    when='D',
    # 设置日志的单位间隔
    interval=1,
    # 保留最新的5个
    backupCount=5,
    encoding='UTF-8'
)

MoreTimeHandler.setLevel(logging.WARNING)
MoreTimeHandler.setFormatter(formatter)

'''
when:指定轮换的时间间隔的单位。常用的值有：
'S' : 秒（例如，每秒轮换）
'M' : 分钟
'H' : 小时
'D' : 天（默认）
'W0'-'W6' : 周天到周六
'midnight' : 每天午夜
'''


# 过滤器
# 可以为记录器设置过滤系统名
# 过滤以指定字符串开头记录器，以.作为层级关联
# flt = logging.Filter('dq.zz')
# 关联到指定的记录器上
# applog.addFilter(flt)

# 自定义过滤器
# 自定义一个过滤的类
class ModuleFilter(logging.Filter):
    def __init__(self, module_name):
        super().__init__()
        self.module_name = module_name

    def filter(self, record):
        return record.modulename == self.module_name


# 创建一个过滤器
module_filter = ModuleFilter('my_module')
consoleHandler.addFilter(module_filter)

# 记录器是可以绑定多个处理器的
applog.addHandler(consoleHandler)
applog.addHandler(MoreTimeHandler)

# applog.debug('debug')
# applog.warning('warning')

applog.debug('debug',extra={'modulename':'my_module'})
applog.debug('debug2',extra={'modulename':'your_module'})
# try:
#     a= 1/0
#     applog.info(a)
# except ZeroDivisionError as e:
#     applog.warning(e)

'''
注意：
    项目无论开发还运行，一定考虑要尽可能降低对数据库服务器的访问
    所以有些必要数据是要存到日志里面的。
'''