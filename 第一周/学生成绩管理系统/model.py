# -*- coding: utf-8 -*-
# @Time     : 2026/1/10 21:20
# @Author   : 宋先旺
# @desc     : 学生类
from dataclasses import dataclass

@dataclass
class Student:
    id: str
    name: str
    age: int
    course: str
    score: float
