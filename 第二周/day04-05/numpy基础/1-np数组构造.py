# -*- coding: utf-8 -*-
# @Time     : 2026/1/13 22:34
# @Author   : 宋先旺
# @desc     :
import numpy as np

# 1. 列表直接构造
list1 = [1,2,3,4]
series = np.array(list1)

# print(series)

# 2. 等差数列
series2 = np.linspace(1,5,11)
print(series2)

# 3. 全为0的矩阵
s3 = np.zeros((2,3))
print(f"全为0的矩阵：{s3}")

# 4. 随机矩阵
s4 = np.random.rand(3) # 服从 0-1 均匀分布的3个随机数
print(s4)
s5 = np.random.randn(3) # N(0,1)的标准正态分布
print(s5)

# 5. np数组合并
# r_ 行合并（上下合并）
# c_ 列合并（左右合并）
s6 = np.r_[np.zeros((2,3)), np.ones((2,3))]
print(f'上下合并数组 {np.zeros((2,3))} 和 {np.ones((2,3))}')
print(s6)
print(type(s6))

s7 = np.c_[np.zeros(3), np.ones(3)]
print(f'左右合并数组 {np.zeros(3)} 和 {np.ones(3)}')
print(s7)

# 6. 维度变化(重新规划维度)
# order='C' - 读取顺序 行
# order='F' - 读取顺序 列
nd6 = np.arange(8).reshape(2,4)
print(nd6)
print("="*30)
print(nd6.reshape((4,2),order='C')) # 4行2列
print("="*30)
print(nd6.reshape((2,4),order='F')) # 按照列，每2个一行，总共4列
print("="*30)

# 7. 切片和索引
nd7 = np.arange(9).reshape(3,3)
print("="*30)
print(nd7)
print("="*30)
print(nd7[:-1,[0,2]]) # 最后一行不取，索引只要第一列和第3列的
