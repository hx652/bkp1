import pandas as pd
import matplotlib.pyplot as plt


file_path = "C:/Users/fainic/Documents/t1.CSV"
# Read csv file
# Arguement parse_dates will turn dataframe into time-indexed sequence
df = pd.read_csv(file_path, encoding="utf-8", parse_dates={'Processed_time': ['Date', 'Time']})
df = df.set_index('Processed_time')

cols = [
    'Core VIDs (avg) [V]', 'Core 0 VID [V]', 'Core 1 VID [V]',
    'Core 2 VID [V]', 'Core 3 VID [V]', 'Core 4 VID [V]', 'Core 5 VID [V]',
    'Core 6 VID [V]', 'Core 7 VID [V]', '核心频率 (avg) [MHz]',
    'Core 0 频率 (perf #3) [MHz]', 'Core 1 频率 (perf #1) [MHz]',
    'Core 2 频率 (perf #1) [MHz]', 'Core 3 频率 (perf #5) [MHz]',
    'Core 4 频率 (perf #2) [MHz]', 'Core 5 频率 (perf #4) [MHz]',
    'Core 6 频率 (perf #7) [MHz]', 'Core 7 频率 (perf #6) [MHz]', '总线频率 [MHz]',
    '核心使用率 (avg) [%]', '最大CPU/线程使用率 [%]', 'CPU 总使用率 [%]',
    '核心使用率 (avg) [%].1', 'CPU 总使用率 [%].1', '核心倍频 (avg) [x]',
    'Core 0 倍频 [x]', 'Core 1 倍频 [x]', 'Core 2 倍频 [x]', 'Core 3 倍频 [x]',
    'Core 4 倍频 [x]', 'Core 5 倍频 [x]', 'Core 6 倍频 [x]', 'Core 7 倍频 [x]',
    'CPU (Tctl/Tdie) [℃]', 'CPU 外壳 (平均) [℃]', 'CPU CCD1 (Tdie) [℃]',
    '核心温度 (avg) [℃]', 'CPU IOD Hotspot [℃]', 'CPU IOD 平均值 [℃]',
    'CPU 封装功率 [W]', '核心功率 (avg) [W]', '错误总数 []', 'Unnamed: 44'
]

for c in cols:
    # 先把值转成字符串、去两端空白，再移除常见的千位符与单位等非数字字符
    cleaned = df[c].astype(str).str.strip()

    # 常见预处理（去掉逗号空格、百分号、单位 "W" 等）：
    # 你可以根据实际情况调整 regex，例如保留小数点和负号
    cleaned = cleaned.str.replace(r'[,\s%A-Za-z\u4e00-\u9fff\[\]\(\)#/:]', '', regex=True)

    # 把空字符串或特定占位符视为 NaN
    cleaned = cleaned.replace({'': None, 'None': None, 'nan': None, 'NaN': None, '—': None, '-': None})

    # 转成数值，无法解析的变为 NaN
    df[c] = pd.to_numeric(cleaned, errors='coerce').astype('float64')

# 3) 检查
# print(df[cols].dtypes)
# print(df[cols].head())
# # print(df.shape)
# print(df.columns)
# print(df.head())
# print(type(df['Core VIDs (avg) [V]'][1]))

plt.figure(figsize=(10,5))
df[['Core VIDs (avg) [V]']].plot(ax=plt.gca())  # pandas.plot 返回 matplotlib Axes
plt.title("CPU 指标随时间变化")
plt.xlabel("Time")
plt.ylabel("Value")
plt.legend()
plt.tight_layout()
plt.show()
