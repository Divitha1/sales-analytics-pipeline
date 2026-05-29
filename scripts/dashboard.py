import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
df = pd.read_csv('data/sales_data.csv')
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month

fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('AI-Powered Sales Analytics Dashboard', fontsize=18, fontweight='bold')

region = df.groupby('region')['revenue'].sum().sort_values(ascending=False)
axes[0,0].bar(region.index, region.values, color='steelblue')
axes[0,0].set_title('Revenue by Region')
axes[0,0].set_ylabel('Total Revenue ($)')

products = df.groupby('product')['revenue'].sum().sort_values(ascending=False)
axes[0,1].bar(products.index, products.values, color='coral')
axes[0,1].set_title('Top Products by Revenue')
axes[0,1].tick_params(axis='x', rotation=45)

monthly = df.groupby('month')['revenue'].sum()
axes[1,0].plot(monthly.index, monthly.values, marker='o', color='green', linewidth=2)
axes[1,0].set_title('Monthly Revenue Trend')
axes[1,0].set_xlabel('Month')
axes[1,0].set_ylabel('Revenue ($)')

reps = df.groupby('sales_rep')['revenue'].sum().sort_values(ascending=False)
axes[1,1].bar(reps.index, reps.values, color='purple')
axes[1,1].set_title('Sales Rep Performance')
axes[1,1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('data/sales_dashboard.png', dpi=150, bbox_inches='tight')
plt.show()
print("Dashboard saved!")