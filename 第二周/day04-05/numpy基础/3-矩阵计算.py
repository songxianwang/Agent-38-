# -*- coding: utf-8 -*-
# @Time     : 2026/1/13 23:09
# @Author   : 宋先旺
# @desc     :
import numpy as np

# 1. 点乘（向量内积）
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a.dot(b))

# 2. 矩阵乘法（ a的行乘以b的列然后相加作为新位置的值 相乘）
# A(m,p) B(p,n) 一定是 A的列数等于B的行数，不然报错
a = np.arange(4).reshape(-1, 4)
print("=" * 30)
print(a)

b = np.arange(-4,0).reshape(4, -1)
print("=" * 30)
print(b)

print("=" * 30)
print(a@b)