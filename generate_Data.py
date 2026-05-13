import pandas as pd
import random
from datetime import datetime, timedelta

# settings
num_rows = 50000  # start small; we’ll scale later

products = [101, 102, 103, 104, 105]
users = list(range(1, 501))
regions = ["North", "South", "East", "West"]
payment_types = ["UPI", "Card", "COD"]

data = []

start_date = datetime(2025, 1, 1)

for i in range(num_rows):
    record = {
        "transaction_id": i + 1,
        "user_id": random.choice(users),
        "product_id": random.choice(products),
        "quantity": random.randint(1, 5),
        "price": round(random.uniform(100, 2000), 2),
        "region": random.choice(regions),
        "payment_type": random.choice(payment_types),
        "timestamp": start_date + timedelta(minutes=i)
    }
    data.append(record)

df = pd.DataFrame(data)

df.to_csv("./data/raw_retail_data.csv", index=False)

print("Data generated:", len(df))