# -*- coding: utf-8 -*-
# @Time     : 2026/1/16 23:30
# @Author   : 宋先旺
# @desc     :
import pandas as pd

data = [[1, 'a', 1.2], [2, 'b', 2.2], [3, 'c', 3.2], [3, 'c', 3.2]]

df = pd.DataFrame(data, columns=['x', 'y', 'z'])

# head() tail()
print(df)
print("=" * 30)

print(df[['x','z']].mean())
print("=" * 30)

print(df[['x','z']].max())
print("=" * 30)

# 返回列表
print(df['x'].unique())
print("=" * 30)

print(df['x'].nunique())
print("=" * 30)

# 获取出现次数（值 次数）
print(df['x'].value_counts())
print("=" * 30)

print(df.drop_duplicates(['x','z'],keep=False))
print("=" * 30)

print(df['z'].replace({3.2:1000}))
print("=" * 30)

data2 = [
    [None, 'a', 1.2],
    [2, None, 2.2],
    [3, 'c', None],
    [4, 5, None],
]

df2 = pd.DataFrame(data2, columns=['x', 'y', 'z'])
print(df2)
print("=" * 30)

# 向下填充
df2 = df2.ffill()
print(df2)
print("=" * 30)

# 向上填充
df2 = df2.bfill()
print(df2)
print("=" * 30)

# 排序(默认升序) ascending=False降序
df2 = df2.sort_values('x',ascending=False)
print(df2)
print("=" * 30)

df2 = df2.sort_values(['x','z'],ascending=[False,True])
print(df2)
print("=" * 30)

# 传入的是行元素组成的Series
df2 = df2[['x','z']].apply(lambda x:x.mean(),axis=1)
print(df2)
print("=" * 30)