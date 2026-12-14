import logging

# 记录器
applog = logging.getLogger('applog')

# 设置记录器级别
applog.setLevel(logging.DEBUG)

# StreamHandler 流式处理器，在控制台输出日志信息，一般于提醒和警告用户。
consoleHandler = logging.StreamHandler()
consoleHandler.setLevel(logging.DEBUG)

# 格式化器
format='%(levelname)s - %(message)s - %(asctime)s  '

formatter = logging.Formatter(format)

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

applog.addHandler(consoleHandler)
applog.addHandler(MoreTimeHandler)

# 过滤器
# 可以为记录器设置过滤系统名
# 过滤以指定字符串开头记录器，以.作为层级关联
flt = logging.Filter('applog')
# 关联到指定的记录器上
applog.addFilter(flt)
