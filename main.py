import pandas as pd
import numpy as np

trade_data = {
    'Pair': ['BTC/USDT', 'ETH/USDT', 'SOL/USDT', 'ADA/USDT'],
    'Leverage': [50, 10, 65, 5],
    'Position_USDT': [1500, 4000, 800, 5000],
    'Stop_Loss_Percent': [2.5, 5.0, 1.5, 10.0]
}

dt_trade_data = pd.DataFrame(trade_data)
print(dt_trade_data)


dt_trade_data['Risks_USDT'] = dt_trade_data["Position_USDT"] * (dt_trade_data["Stop_Loss_Percent"] / 100)
print(dt_trade_data)

big_leverage = dt_trade_data[dt_trade_data["Leverage"] > 20]

print(big_leverage)

dt_trade_data.drop('Stop_Loss_Percent',axis=1, inplace=True)

print(dt_trade_data)