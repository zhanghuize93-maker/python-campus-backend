# 模块 包 库 ：相当是一个具有一定功能的文件或是项目
'''
模块：集合、第三方
模块导入
1、直接导入：import 库名
2、起别名：import time as te
3、引用库中部分功能：from flask import Flask,render_template
4、引用库中的全部：from flask import * 一般很少用

导入规则：
1、先从当前项目目录查找符合条件。
2、当前项目中没有，然后再从本地环境中去查找

注意：
1、未来给文件起名的时候，尽量不要用模块名命名。
'''
# import test1  # 教学示意，需同目录下有 test1.py

# 系统变量：   __变量名__
# __name__
# 通过__name__系统变量，可能判断当前文件是否是独立运行
# if __name__=='__main__':
#     # 如果独立运行，则执行这里的代码
#     print('这是test.py')

# 第三方模块安装
# pip 是python自带的一个软件仓库管理软件，可以用来安装第三方库
'''
pip常用命令：
pip list 列出当前环境中所有安装好的库
pip show 库名 查看指定的库的安装情况以及相关信息
pip uninstall 库名 卸载指定的库
'''
# 格式：pip install 库名  ## 默认从国外服务器去下载安装，不推荐。
# 镜像安装： pip install 库名 -i url
# 安装pygame:  pip install pygame -i https://pypi.tuna.tsinghua.edu.cn/simple

# 配置默认下载地址：pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
# 配置方法：在本地cmd里进行配置
# 配置完成之后，以后安装时，直接运行pip install 库名  即可

# 面向对象：项目通过指定的类或方法来实现某些功能和需求。
# 面向过程：项目是通过控制流程来实现最终目的的一种开发模式。

# 类
'''
格式：
class 类名[ (继承类) ]:
    类里的内容

类里的内容：
属性：类里的变量。是指一些变量的值。
方法：类里的函数或是类。具有一定功能的函数或类。

类里面的函数（方法）的参数里第一个必须是self
'''
# 定义一个学生类
class Student:
    # 类中的属性
    money = 10
    # 类中的方法（函数）
    # 初始化函数（系统函数）
    def __init__(self,name='张',age=18,sex='男'):
        # 将外部传入的参数赋值给类中变量
        self.name = name
        self.age = age
        self.sex = sex

        self._baohu = '保护'
        self.__father = '张某'

        self.classname = '一班'

    def eat(self):
        print(self.classname,self.name,'吃饭了')
        print(f'我爸有{self.money}元')

    def drink(self):
        print(self.name,'喝水了')

    # 可以将函数作为属性（变量）来使用
    # 类和函数都有两默认方法：getter,setter
    @property # 将father()修改成变量father，默认激发getter()
    def father(self):
        print('father有人调用了')
        return self.__father
    # 通过调用father.setter来执行指定函数
    # 函数名称要与father.setter中的father保持一致
    @father.setter
    def father(self,father):
        self.__father = father

    def get_father(self):
        return self.__father

    def set_father(self,name):
        self.__father=name


# 调用类,括号必须写
# 创建实例（对象）：就是定义一个变量，把指定的类赋给这个变量，这个变理成为这个类复制体，也被称为实例
# 实例可以调用类中属性（变量）和方法（函数或子类）
# 实例继承了类里的属性和方法，也可以对继承过来的属性进行修改。

# 类里变量和函数的访问权限
'''
公有权限：对名称没有要求。
受保护的：是_开头的变量或是类，正常只能内部调用外部不允许调用，但实际上外部是可以调用的。

私有权限: 是__开头的变量或是类，只能内问调用，外部调用不了
'''

# # 调用和修改私有变量
# print(student.father)
# student.father='赵某'
# print(student.father)
# # 调用和修改私有变量
# print(student.get_father())
# student.set_father('李某')
# print(student.get_father())

# 继承
'''
格式：
class 类名(父类)：
    def __init__(self):
        pass
        
    def abc(self):
        pass
'''

class Zhangsai(Student):
    def __init__(self,height,name='张三',age=18,sex='男'):
        super().__init__(name,age,sex)
        '''
        self.name = name
        self.age = age
        self.sex = sex
        '''
        self.height=height
    def hello(self):
        print('我是张三，你好。')

    # 重写父类中的方法:覆盖
    def eat(self):
        print('我是张三，我爱吃面条')

    #调用父类的方法
    def heishui(self):
        super().drink()
        print('张三没喝饱')
        print(self.height,self.name,self.age)

# 创建对象
# zs = Zhangsai(180)
# zs.hello()
# zs.eat()
# zs.heishui()

#调用父类的方法
'''
调用父类的基础函数:super()
功能：把父类中的指定值或是方法引到自己的方法中。
'''

# 多继承
'''
格式：
class 类名(父类,父类....)：
    def __init__(self):
        pass

    def abc(self):
        pass

注意：
1、多继承的类与类之间不能继承关系
2、如果继承类与类之间有同名方法（函数）存在时，按继承顺序，执行先继承的方法
'''
class Zhang:
    def eat(self):
        print('Zhang eat')

class XiaoZhang(Zhang,Student):
    pass

xz = XiaoZhang()

xz.eat()
