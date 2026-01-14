# -*- coding: utf-8 -*-
# @Time     : 2026/1/14 23:12
# @Author   : 宋先旺
# @desc     :
import numpy as np

# 举证乘法（3层for循环）
M1 = np.random.rand(2, 3)
print(M1)
print("=" * 30)
M2 = np.random.rand(3, 4)
print(M2)
print("=" * 30)
res = np.empty((M1.shape[0], M2.shape[1]))
# 注意: 这些不是随机生成的数，而是内存垃圾（Garbage Values）
# np.empty 只是向操作系统申请了一块内存地址，并没有把这块内存里的旧数据清理掉
# 优点: 比 np.zeros 或 np.ones 快，因为它跳过了将内存设为 0 或 1 的步骤
print(res)
print("=" * 30)

# 前两层循环 (i 和 j) 的作用是遍历结果矩阵 res 的每一个格子。
# 对于结果矩阵中的每一个位置 (i, j)，我们需要计算一个数值填进去。
for i in range(M1.shape[0]):
    for j in range(M2.shape[1]):
        # 累加器
        item = 0
        # 计算 点积
        for k in range(M1.shape[1]):
            item += M1[i][k] * M2[k][j]
        res[i][j] = item
print(res)
print("=" * 30)

# 验证
print(((M1 @ M2 - res) < 1e-15).all())
print("=" * 30)

# 转为列表推导式
res_list = [
    [sum(M1[i][k] * M2[k][j] for k in range(M2.shape[0])) for j in range(M2.shape[1])]
    for i in range(M1.shape[0])
]

res2 = np.array(res_list)
print(res2)
print("=" * 30)
# 验证
print(((M1 @ M2 - res2) < 1e-15).all())
print("=" * 30)
