import numpy as np
import plotly.express as px
import pandas as pd

# 設定參數
num_balls = 2000  # @param {type:"integer"}
num_layers = 12   # @param {type:"integer"}

# 模擬高爾頓板邏輯
# 每一顆球在每一層有 0.5 的機率向右走
data = np.random.binomial(num_layers, 0.5, num_balls)

# 整理數據
df = pd.DataFrame({'位置': data})

# 繪製互動式圖表
fig = px.histogram(df, x='位置', 
                   nbins=num_layers + 1,
                   title=f"高爾頓板模擬結果 (球數: {num_balls}, 層數: {num_layers})",
                   labels={'位置': '底部槽位', 'count': '球的數量'},
                   range_x=[-0.5, num_layers + 0.5],
                   template='plotly_white')

fig.update_layout(bargap=0.2)
fig.show()
