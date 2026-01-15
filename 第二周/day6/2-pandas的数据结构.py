# -*- coding: utf-8 -*-
# @Time     : 2026/1/15 23:48
# @Author   : 宋先旺
# @desc     :
import pandas as pd

# 存储一维 ： Series
s = pd.Series(data=[100, 'a', {'dict1': 5}], index=pd.Index(['id1', 20, 'third'], name='my_idx'), dtype='object',
              name='my_name')

print(s)
print("=" * 30)

# 数据类型：object（默认纯字符串序列认为是object）
print(s.values)
print("=" * 30)

print(s.index)
print("=" * 30)

print(s.dtypes)
print("=" * 30)

print(s[20])  # 索引直达数据
print("=" * 30)

# DataFrame 在 Series 基础上增加列索引
data = [[1, 'a', 1.2], [2, 'b', 2.2], [3, 'c', 3.2]]
df = pd.DataFrame(data, index=['row%d' % i for i in range(3)], columns=['x', 'y', 'z'])
print(df)
print("=" * 30)

df = pd.DataFrame(data={'col_0':[1,2,3],'col_1':[4,5,6],'col_2':[7,8,9]},index=['row%i'%i for i in range(3)])
print(df)
print("=" * 30)

# 单个列
print(df['col_0'])
print("=" * 30)

# 多个列
print(df[['col_1', 'col_2']])
print("=" * 30)

print(df.dtypes)
print("=" * 30)