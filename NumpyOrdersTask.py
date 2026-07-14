import numpy as np

# ─────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────
np.random.seed(42)

DAYS = 30
COLUMNS = ['Orders', 'Revenue', 'New_Customers']

# ─────────────────────────────────────────
# DATA GENERATION
# ─────────────────────────────────────────
orders = np.random.randint(50, 501, size=DAYS)
revenue = np.random.randint(1000, 50001, size=DAYS)
new_customers = np.random.randint(10, 201, size=DAYS)

# Stack into 2D array: (DAYS, 3)
sales = np.column_stack([orders, revenue, new_customers])

print("=" * 50)
print("SALES ANALYSIS REPORT")
print("=" * 50)
print(f"\nFirst 5 days:\n{sales[:5]}")
print(f"\nDataset shape: {sales.shape}")

# ─────────────────────────────────────────
# SECTION 1: AGGREGATES
# ─────────────────────────────────────────
total_orders = np.sum(orders)
total_revenue = np.sum(revenue)
avg_new_customers = np.mean(new_customers)

print(f"\n--- Aggregates ---")
print(f"Total Orders:      {total_orders:,}")
print(f"Total Revenue:     ${total_revenue:,}")
print(f"Avg New Customers: {avg_new_customers:.1f}/day")

# ─────────────────────────────────────────
# SECTION 2: CUMULATIVE & DIFF
# ─────────────────────────────────────────
cumulative_revenue = np.cumsum(revenue)
daily_order_diff = np.diff(orders)

print(f"\n--- Cumulative Revenue (first 5 days) ---")
print(cumulative_revenue[:5])

print(f"\n--- Daily Order Changes (first 5) ---")
print(daily_order_diff[:5])

# ─────────────────────────────────────────
# SECTION 3: HIGH PERFORMANCE DAYS
# ─────────────────────────────────────────
high_revenue_days = np.sum(revenue > 30_000)
avg_orders_on_high_days = np.mean(orders[revenue > 30_000])

print(f"\n--- High Performance ---")
print(f"Days with revenue > $30k: {high_revenue_days}")
print(f"Avg orders on high days: {avg_orders_on_high_days:.0f}")

# ─────────────────────────────────────────
# SECTION 4: PERCENTILES
# ─────────────────────────────────────────
p25 = np.percentile(revenue, 25)
p75 = np.percentile(revenue, 75)
iqr = p75 - p25

print(f"\n--- Revenue Distribution ---")
print(f"25th percentile: ${p25:,.0f}")
print(f"75th percentile: ${p75:,.0f}")
print(f"IQR:             ${iqr:,.0f}")

# ─────────────────────────────────────────
# SECTION 5: CORRELATIONS
# ─────────────────────────────────────────
def describe_correlation(r: float) -> str:
    """Map correlation coefficient to descriptive label."""
    if r > 0.7:
        return "strong positive"
    elif r > 0.3:
        return "moderate positive"
    elif r > 0:
        return "weak positive"
    elif r > -0.3:
        return "weak negative"
    elif r > -0.7:
        return "moderate negative"
    else:
        return "strong negative"

corr_orders_revenue = np.corrcoef(orders, revenue)[0, 1]
corr_customers_revenue = np.corrcoef(new_customers, revenue)[0, 1]

print(f"\n--- Correlations ---")
print(f"Orders-Revenue:      {corr_orders_revenue:.3f} ({describe_correlation(corr_orders_revenue)})")
print(f"NewCustomers-Revenue: {corr_customers_revenue:.3f} ({describe_correlation(corr_customers_revenue)})")

# ─────────────────────────────────────────
# SECTION 6: STAR DAYS (Bonus)
# ─────────────────────────────────────────
p90_orders = np.percentile(orders, 90)
p90_revenue = np.percentile(revenue, 90)

is_star = (orders > p90_orders) & (revenue > p90_revenue)
star_days_count = np.sum(is_star)
star_day_indices = np.where(is_star)[0]

print(f"\n--- Star Days (90th percentile in both) ---")
print(f"Count: {star_days_count}")
if star_days_count > 0:
    print(f"Days: {star_day_indices + 1}")  # +1 for human-readable

# ─────────────────────────────────────────
# SECTION 7: SAVE & SUMMARY
# ─────────────────────────────────────────
np.save("sales_analysis.npy", sales)
loaded = np.load("sales_analysis.npy")

print(f"\n{'=' * 50}")
print("FINAL SUMMARY")
print(f"{'=' * 50}")
print(f"Period:              30 days")
print(f"Total Orders:        {total_orders:,}")
print(f"Total Revenue:       ${total_revenue:,}")
print(f"Revenue 25th/75th:   ${p25:,.0f} / ${p75:,.0f}")
print(f"Star Days:           {star_days_count}")
print(f"File saved:          sales_analysis.npy")
print(f"File loaded shape:   {loaded.shape}")
