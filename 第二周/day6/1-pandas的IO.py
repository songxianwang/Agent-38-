# -*- coding: utf-8 -*-
# @Time     : 2026/1/14 23:06
# @Author   : 宋先旺
# @desc     : pandas读取数据
import pandas as pd

csv_path = r''
df_csv = pd.read_csv(csv_path)
print(df_csv)

text_path = r''
# 扩展：sep - 指定分隔符（但是需要指定python为引擎）
df_text = pd.read_table(text_path,sep=' ',engine='python')
print(df_text)

excel_path = r''
df_excel = pd.read_excel(excel_path)
print(df_excel)

"""
header=None - 第一列不作为列头
index_col - 指定列为索引
usecols - 指定要哪些列
parse_dataes - 指定列转为时间列
nrows - 指定行数
"""

# 数据写出
output_file = r''
# 导出时，去掉索引列
df_excel.to_excel(output_file,index=False)

