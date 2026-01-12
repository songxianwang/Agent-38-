# -*- coding: utf-8 -*-
# @Time     : 2026/1/12 21:40
# @Author   : 宋先旺
# @desc     :

# 装饰器：不该原有函数的基础上增加新功能
# 三句话：外层返回内层引用，内层参数由函数提供，外层参数就是函数引用
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f'耗时：{end - start:.2f} 秒')
    return wrapper

@timer
def run_code():
    for i in range(0,200):
        print("正在计算")
        time.sleep(0.01)
# run_code()

# 迭代器：一次性，统一遍历
list1 = ["苹果","例子","橘子"]
ite = iter(list1)
print(next(ite))
print(next(ite))
# print(next(ite)) # 橘子，但是不打印了

# 生成器
def get_list():
    # 吃内存
    return [i for i in range(0,1000000)]
def get_generator():
    # 不吃内存，会有标记
    for i in range(0,1000000):
        yield i
print(get_list())
g = get_generator()
print(next(g))
print(next(g))

"""
概念,核心关键字,作用,适用场景
装饰器："@, 闭包" - 不改变原有函数基础上功能增强 - 日志记录、性能测试、权限验证、缓存
迭代器：__next__ - 统一遍历 - 需要手动控制遍历节奏，或者底层数据结构设计
生成器：yield - 节省内存,读取超大文件（如 10GB 日志） - 流式数据处理
"""