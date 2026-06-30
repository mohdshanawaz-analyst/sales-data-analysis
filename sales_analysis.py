import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("=" * 60)
print("SALES DATA CLEANING & ANALYSIS")
print("=" * 60)

# ============================================================================
# STEP 1: CREATE SAMPLE MESSY DATA (In real work, you'd load CSV)
# ============================================================================

np.random.seed(42)
n_records = 5000

# Create intentionally messy data
data = {
    'Transaction_ID': range(1, n_records + 1),
    'Date': pd.date_range('2023-01-01', periods=n_records, freq='8h'),
    'Product_Category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Food', 
                                          'Electronics', 'Clothing', 'Home', None], n_records),
    'Region': np.random.choice(['North', 'NORTH', 'north', 'South', 'East', 'WEST', 'West'], n_records),
    'Quantity': np.random.randint(1, 20, n_records),
    'Unit_Price': np.random.uniform(100, 5000, n_records),
    'Sales_Amount': np.random.uniform(500, 50000, n_records),
}

df = pd.DataFrame(data)

# Introduce some quality issues
df.loc[np.random.choice(df.index, 100), 'Sales_Amount'] = np.nan  # Missing values
df.loc[np.random.choice(df.index, 50), 'Sales_Amount'] = -np.random.uniform(100, 1000, 50)  # Negative values
df = pd.concat([df, df.sample(100)], ignore_index=True)  # Duplicates

print("\n📊 RAW DATA SHAPE:", df.shape)
print("\n🔴 DATA QUALITY ISSUES:")
print(f"  • Missing values: {df.isnull().sum().sum()}")
print(f"  • Duplicates: {df.duplicated().sum()}")
print(f"  • Negative sales: {(df['Sales_Amount'] < 0).sum()}")
print(f"\nFirst few rows (messy):")
print(df.head(10))

# ============================================================================
# STEP 2: DATA CLEANING
# ============================================================================

print("\n\n" + "=" * 60)
print("CLEANING PROCESS")
print("=" * 60)

# 2.1: Remove duplicates
print("\n✓ Removing duplicates...")
initial_count = len(df)
df = df.drop_duplicates(subset=['Transaction_ID'], keep='first')
print(f"  Removed {initial_count - len(df)} duplicate records")

# 2.2: Handle missing values
print("\n✓ Handling missing values...")
missing_before = df['Product_Category'].isnull().sum()
df['Product_Category'] = df['Product_Category'].fillna(df['Product_Category'].mode()[0])
print(f"  Filled {missing_before} missing Product_Category values with mode")

# 2.3: Handle missing sales amounts (forward fill then mean)
missing_sales = df['Sales_Amount'].isnull().sum()
df['Sales_Amount'] = df['Sales_Amount'].fillna(df['Sales_Amount'].mean())
print(f"  Filled {missing_sales} missing Sales_Amount values with mean")

# 2.4: Remove invalid records (negative sales)
print("\n✓ Removing invalid records...")
invalid_count = (df['Sales_Amount'] < 0).sum()
df = df[df['Sales_Amount'] >= 0]
print(f"  Removed {invalid_count} records with negative sales")

# 2.5: Standardize region names
print("\n✓ Standardizing region names...")
df['Region'] = df['Region'].str.strip().str.title()
print(f"  Standardized regions: {df['Region'].unique()}")

# 2.6: Remove outliers (optional - sales > 3 std dev)
print("\n✓ Handling outliers...")
outlier_count = 0
mean_sales = df['Sales_Amount'].mean()
std_sales = df['Sales_Amount'].std()
threshold = mean_sales + (3 * std_sales)
outliers_before = len(df)
df = df[df['Sales_Amount'] <= threshold]
outlier_count = outliers_before - len(df)
print(f"  Removed {outlier_count} outlier records")

print(f"\n✅ CLEANED DATA SHAPE: {df.shape}")
print(f"   Total records removed: {initial_count - len(df)}")

# ============================================================================
# STEP 3: EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================================

print("\n\n" + "=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# 3.1: Basic statistics
print("\n📈 SUMMARY STATISTICS:")
print(df[['Sales_Amount', 'Quantity', 'Unit_Price']].describe().round(2))

# 3.2: Category analysis
print("\n📦 SALES BY PRODUCT CATEGORY:")
category_sales = df.groupby('Product_Category')['Sales_Amount'].agg(['sum', 'mean', 'count']).round(2)
category_sales.columns = ['Total_Revenue', 'Avg_Transaction', 'Count']
print(category_sales)

# 3.3: Region analysis
print("\n🗺️  SALES BY REGION:")
region_sales = df.groupby('Region')['Sales_Amount'].agg(['sum', 'mean', 'count']).round(2)
region_sales.columns = ['Total_Revenue', 'Avg_Transaction', 'Count']
print(region_sales)

# 3.4: Time-based analysis
print("\n📅 MONTHLY TREND:")
df['Month'] = df['Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales_Amount'].sum().round(2)
print(monthly_sales)

# ============================================================================
# STEP 4: VISUALIZATIONS
# ============================================================================

print("\n\n" + "=" * 60)
print("GENERATING VISUALIZATIONS")
print("=" * 60)

fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Sales Data Analysis Dashboard', fontsize=16, fontweight='bold')

# Plot 1: Sales by Region
ax1 = axes[0, 0]
region_sales['Total_Revenue'].plot(kind='bar', ax=ax1, color='steelblue')
ax1.set_title('Total Revenue by Region')
ax1.set_ylabel('Revenue (₹)')
ax1.set_xlabel('Region')
ax1.tick_params(axis='x', rotation=45)

# Plot 2: Sales by Category
ax2 = axes[0, 1]
category_sales['Total_Revenue'].plot(kind='barh', ax=ax2, color='coral')
ax2.set_title('Total Revenue by Product Category')
ax2.set_xlabel('Revenue (₹)')

# Plot 3: Sales distribution
ax3 = axes[1, 0]
ax3.hist(df['Sales_Amount'], bins=50, color='green', alpha=0.7, edgecolor='black')
ax3.set_title('Distribution of Transaction Values')
ax3.set_xlabel('Sales Amount (₹)')
ax3.set_ylabel('Frequency')

# Plot 4: Monthly trend
ax4 = axes[1, 1]
monthly_sales.plot(ax=ax4, marker='o', color='purple', linewidth=2)
ax4.set_title('Monthly Sales Trend')
ax4.set_ylabel('Revenue (₹)')
ax4.set_xlabel('Month')
ax4.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('sales_analysis_dashboard.png', dpi=300, bbox_inches='tight')
print("✅ Dashboard saved as 'sales_analysis_dashboard.png'")
plt.show()

# ============================================================================
# STEP 5: KEY INSIGHTS
# ============================================================================

print("\n\n" + "=" * 60)
print("KEY INSIGHTS & BUSINESS RECOMMENDATIONS")
print("=" * 60)

top_region = region_sales['Total_Revenue'].idxmax()
top_category = category_sales['Total_Revenue'].idxmax()
avg_transaction = df['Sales_Amount'].mean()
total_revenue = df['Sales_Amount'].sum()

print(f"\n💡 KEY FINDINGS:")
print(f"  • Total Revenue: ₹{total_revenue:,.2f}")
print(f"  • Average Transaction: ₹{avg_transaction:,.2f}")
print(f"  • Best Performing Region: {top_region} (₹{region_sales.loc[top_region, 'Total_Revenue']:,.2f})")
print(f"  • Best Performing Category: {top_category} (₹{category_sales.loc[top_category, 'Total_Revenue']:,.2f})")
print(f"  • Total Transactions: {len(df):,}")

# ============================================================================
# STEP 6: EXPORT CLEANED DATA
# ============================================================================

print("\n\n" + "=" * 60)
print("EXPORTING CLEANED DATA")
print("=" * 60)

df_export = df.copy()
df_export.to_csv('cleaned_sales_data.csv', index=False)
print("✅ Cleaned data exported to 'cleaned_sales_data.csv'")

# Summary report
summary = {
    'Metric': ['Total Records', 'Records After Cleaning', 'Data Quality %', 
               'Total Revenue', 'Avg Transaction', 'Top Region', 'Top Category'],
    'Value': [initial_count, len(df), f"{(len(df)/initial_count)*100:.1f}%", 
              f"₹{total_revenue:,.0f}", f"₹{avg_transaction:,.0f}", top_region, top_category]
}

summary_df = pd.DataFrame(summary)
summary_df.to_csv('analysis_summary.csv', index=False)
print("✅ Summary report exported to 'analysis_summary.csv'")

print("\n" + "=" * 60)
print("✅ ANALYSIS COMPLETE!")
print("=" * 60)
