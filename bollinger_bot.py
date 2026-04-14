# 布林带量化策略示例
import pandas as pd
import numpy as np

# 这里假设你已经有历史价格数据 DataFrame: df，包含列 'close'
# 也可以从API获取实时数据

length = 20  # 布林带窗口
mult = 3     # 标准差倍数

df['mid'] = df['close'].rolling(window=length).mean()
df['std'] = df['close'].rolling(window=length).std()
df['upper'] = df['mid'] + mult * df['std']
df['lower'] = df['mid'] - mult * df['std']

# 顺势/反转切换信号
df['longSignal'] = (df['close'] > df['upper'])
df['shortSignal'] = (df['close'] < df['lower'])

# 状态控制，避免重复开仓
df['state'] = 0
for i in range(1, len(df)):
    if df['longSignal'].iloc[i] and df['state'].iloc[i-1] != 1:
        df['state'].iloc[i] = 1
    elif df['shortSignal'].iloc[i] and df['state'].iloc[i-1] != -1:
        df['state'].iloc[i] = -1
    else:
        df['state'].iloc[i] = df['state'].iloc[i-1]

print(df[['close','upper','lower','state']])
