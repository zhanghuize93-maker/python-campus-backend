import gevent
import time


# 创建测试函数
def work(msg):

    for i in range(10):
        print(i,msg)
        gevent.sleep(1)


if __name__ == "__main__":

    start_time = time.time()

    # 创建任务队列
    w1 = gevent.spawn( work,'我是一号，请等待我1秒' )
    w2 = gevent.spawn( work,'我是二号，请等待我1秒' )
    w3 = gevent.spawn( work,'我是三号，请等待我1秒' )

    # 启动并等待任务完成
    gevent.joinall( [w1,w2,w3] )

    # 获取执行完成之后的时间
    end_time = time.time()

    print(end_time - start_time)
