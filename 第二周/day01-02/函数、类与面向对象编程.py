# -*- coding: utf-8 -*-
# @Time     : 2026/1/12 21:28
# @Author   : 宋先旺
# @desc     : 封装继承多态

# 封装
class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    def get_info(self):
        return f"姓名：{self._name}, 年龄: {self._age}"

    def work(self):
        return '人类在生活...'

# 继承
class Student(Person):
    def __init__(self, name, age,score):
        super().__init__(name, age)
        self.__score = score

    def set_score(self, score):
        if score < 0 or score > 100:
            print('学生成绩必须在 0~100 之间！')
        else :
            self.__score = score

    def get_score(self):
        return self.__score

    def work(self):
        return '学生在教室听课，做笔记...'

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.__subject = subject

    def get_subject(self):
        return self.__subject

    def work(self):
        return f"老师在讲台上教 {self.get_subject()}"

# 1. 实例化对象
s1 = Student("张三", 18, 90)
t1 = Teacher("李老师", 35, "Python编程")

# 2. 演示【继承】：子类直接使用了父类的 get_info 方法
print(f"学生信息 -> {s1.get_info()}")
print(f"老师信息 -> {t1.get_info()}")

# 3. 演示【封装】：试图直接改成绩 vs 通过方法改
# s1.__score = -100  # 报错或无效（Python会将双下划线变量改名，无法直接访问）
print("\n--- 封装演示 ---")
s1.set_score(150)    # 被逻辑拦截
s1.set_score(95)     # 成功

# 4. 演示【多态】：不管是老师还是学生，统一管理
print("\n--- 多态演示 ---")
people_list = [s1, t1]  # 把不同对象放在同一个列表里

for p in people_list:
    # 我只管调用 work()，具体谁做什么，由对象自己决定
    print(f"{p._name} 在做什么? -> {p.work()}")