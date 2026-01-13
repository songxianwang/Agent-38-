# -*- coding: utf-8 -*-
# @Time     : 2026/1/13 23:02
# @Author   : 宋先旺
# @desc     :
import numpy as np

res = 3 * np.ones((2, 2)) + 5  # 先乘3在加5
print(res)

print("=" * 30)

# 一维数组和二维数组
# Ak B(m,n) 等价于 A(1,k)
nd1 = np.ones(3) + np.ones((2, 3))
print(nd1)

print("=" * 30)
# 当 k!=n 且 k,n 都不是1时会报错
nd2 = np.ones(6) + np.ones((3, 1))
print(nd2)

print("=" * 30)
nd3 = np.ones(1) + np.ones((5, 3))
print(nd3)

print("=" * 30)

