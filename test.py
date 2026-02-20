import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Settings from the assessment document
rows = 10000
start_date = datetime(2024, 1, 1)

# Generate timestamps
timestamps = [start_date + timedelta(hours=i) for i in range(rows)]

# Generate synthetic price data
np.random.seed(42)
close_prices = 100 + np.cumsum(np.random.randn(rows)) 

data = {
    "timestamp": timestamps,
    "open": close_prices - np.random.rand(rows),
    "high": close_prices + np.random.rand(rows),
    "low": close_prices - np.random.rand(rows),
    "close": close_prices,
    "volume_btc": np.random.randint(1, 50, size=rows),
    "volume_usd": np.random.randint(1000, 50000, size=rows)
}

df = pd.DataFrame(data)
df.to_csv("data.csv", index=False)
print("Successfully generated data.csv with 10,000 rows.")