'''
FLASK是Python当前最流行的两大WEB框架之一。
FLASK是第三方库，用之前需要手动安装
安装：pip install flask

WEB应用：
1、将一个项目应用布到服务器上，然后通过http来进行访问
2、通过http协议可以实现客户端与终端的数据交互。

TCP和HTTP的区别：
1、http是通用。
2、TCP通信协议基于双工通信。
3、http属于一次性半单工通信。https://baidu.com
'''
# 如果要接收get传值，需要引requet
# 路由跳转需要引入 redirect 和 url_for
from flask import Flask,request,redirect,url_for


# 创建对象
app = Flask(__name__)

# 创建路由
'''
路由：
WEB应用：将项目通过WEB服务进行发布，因为URL一次只能访问一个应用（文件）
        WEB项目需要指定首页，如果访问其他页面，需要通过更改URL地址进行变更。
路由：
1、可以表示实际地址：URL的实际地址：xxx.com   xxx.com/abc/1.jpg
2、可以用来虚拟地址：abc/1.jpg    xxx.com/aaa/1.jpg
'''

# 设置首页的路由
@app.route('/')
def hello_world():
    with open('../index.html', 'r', encoding='UTF-8') as f:
        return f.read()

# 多路由设置
@app.route('/news')
def news_info():
    with open('news.txt', 'r', encoding='UTF-8') as f:
        return f.read()

# 路由传值
# 类型：get post
# get传值：通过在URL的尾部添加?参数名=参数值&参数名=参数值
# 常规传值：http://127.0.0.1:5000/user?name=tom
@app.route('/user')
def user():
    # 获取get值传
    name = request.args.get('name')
    return redirect(f'https://www.iqiyi.com/search/{name}')

# 伪静态传值方式
# 常规传值：http://127.0.0.1:5000/user?name=tom
# 伪静态值传：http://127.0.0.1:5000/user/tom/18
@app.route('/user2/<name>/<age>')
def user2(name,age):
    return f'name:{name},age:{age}'

# post传值

@app.route('/post_demo',methods=['post'])
def post_demo():
    name = request.form['name']
    return name

# 路由跳转
# 当访问/goto 跳回到指定页面
@app.route('/goto')
def go_demo():
    wd = request.args.get('name')
    if wd is not None:
        #1、应用redirect(URL)
        return redirect(f'https://baidu.com/s?wd={wd}')
    else:
        # url_for(函数名)
        return redirect(url_for('news_info'))

if __name__ == "__main__":
    app.run(
        host='192.168.0.144',
        port=10086
    )