# 引入socket模块，是系统自带的不需要安装
import socket

# 创建socket对象
sk = socket.socket()

# 创建连接对象
ip_port = ('127.0.0.1',8888)

# 将连接对象与socket对象进行绑定。
sk.bind(ip_port)

# 设置服务端最大连接数
sk.listen(10)

# 业务逻辑，建立无限循环用来接收数据
while True:
    # 打印提示信息
    print('正在等待接收数据。。。。')
    # 定义一个提示信息
    msg = '连接成功'

    # 创建接收数据对象，等待连接对象与客户地址
    # 变量赋值：变量1，变量2 = 值1，值2
    conn , adresss = sk.accept()

    # 为客户端发送数据
    # python 3.X以上版本，发送的数据格式都是byte类型
    # 如果数据中包含中文，需要进行编码（不是解码）
    conn.send( msg.encode('utf-8') )

    # 以上是前期准备====================================

    # 当有用户接入
    # 建立死循环，用来不停接收用户的反应
    while True:

        # 定义接收用户信息的对象
        data = conn.recv(1024)
        # 打印用户传过来信息
        # 对信息进行解码
        print('客户端：',data.decode('utf-8'))

        # 判断用户的传值
        if data == 'exit':
            # 跳出当前循环
            break

        # 给客户发消息
        conn.send('你说的是:'.encode('utf-8') + data)
