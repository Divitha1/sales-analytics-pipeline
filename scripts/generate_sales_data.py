# generate_sales_data.py
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)

regions     = ['North', 'South', 'East', 'West', 'Central']
products    = ['Laptop', 'Phone', 'Tablet', 'Monitor', 'Keyboard', 'Mouse', 'Headphones']
salespeople = ['Alice', 'Bob', 'Carol', 'David', 'Eva', 'Frank', 'Grace']

def generate_sales(n=1000):
    start = datetime(2023, 1, 1)
    rows  = []
    for i in range(n):
        date     = start + timedelta(days=random.randint(0, 365))
        product  = random.choice(products)
        region   = random.choice(regions)
        rep      = random.choice(salespeople)
        qty      = random.randint(1, 20)
        price    = round(random.uniform(50, 2000), 2)
        discount = round(random.uniform(0, 0.30), 2)
        revenue  = round(qty * price * (1 - discount), 2)
        rows.append({
            'sale_id':      i + 1,
            'date':         date.strftime('%Y-%m-%d'),
            'product':      product,
            'region':       region,
            'sales_rep':    rep,
            'quantity':     qty,
            'unit_price':   price,
            'discount':     discount,
            'revenue':      revenue,
            'customer_id':  f'CUST{random.randint(1000, 9999)}'
        })
    return pd.DataFrame(rows)

df = generate_sales(1000)
df.to_csv('sales_data.csv', index=False)
print(f"Generated {len(df)} rows")
print(df.head())
print(f"\nTotal revenue: ${df['revenue'].sum():,.2f}")