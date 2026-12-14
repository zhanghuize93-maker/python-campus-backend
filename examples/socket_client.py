import socket

# 创建socket对象
sk = socket.socket()

# 定义目标服务器的地址
ip_port = ('127.0.0.1',8888)

# 连接服务器
sk.connect(ip_port)

# 建立死循环，不断获取数据
while True:

    # 接收服务端传来的数据
    data = sk.recv(1024)

    # 打印服务端传来的数据
    print(data.decode('utf-8'))

    # 让用户发送消息
    msg_input = input('请输入要发送的信息：')

    # 客户端向服务端发送数据
    sk.send(msg_input.encode('utf-8'))

    # 判断用户消息
    if msg_input == 'exit':
        break