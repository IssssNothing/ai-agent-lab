#工具类的引入
import math

# 字符串的定义，变量不像java需要提前设置好类型，直接使用即可。单行的使用与java一致，多行的就需要"""三引号,包括换行也能够显示
str_01 = """
    '字符串'定义"测试"
"""
print(str_01)

"""
    也可以用这种方式进行注释的编写
"""
#-----------------------
# 各种基础类型的参数
type_str = "String类型"
type_int = 3
type_float = 20.1
type_bool = True
#python中的数组是可以同时放入数字、字符串的
type_arr = [2,3, "测试"]
#键值对类型也是一样的
type_map = {"key":"value", "key2":22}
#类似于图
type_groupMap = {("key",23):4}
# ---------------------------
# java中的scan，因为会阻塞代码 所以先注释掉
# scanName = input("类似java的scan")
# print(scanName)

#引入类的调用方式是一致的
print(math.sqrt(4))

#这里要注意，如果类里面的类型不是全数字类型，可能会报错
number_group = [2,3,4,5,6, 9.2]
print(max(number_group))

#判断分支，注意python是以分隔符来判断是否结束了if和else
if type_bool:
    print("执行了正确的分支")

type_bool = False
if type_bool:
    print("执行了正确的分支")
print("这个位置已经不在if里面了")
#数组类型的concat
if 9.2 in number_group:
    print("9.2存在number_group中")

#发现了一个神奇的print用法，字符串是可以乘的，乘的数量是重复的次数
type_str = type_str * 2
print(type_str)

#python的与或非是 and or not ，他们是有运算顺序的 not > and > or 当然，可以用括号避免掉
if not 3>2 and 4>5 or 3==3:
    print("or条件生效了")
