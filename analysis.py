import pandas as pd

df = pd.read_csv("European_Bank.csv")

print(df.head())
# Dataset ki total rows aur columns
print("\nDataset Shape:")
print(df.shape)

# Missing values check karna
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate rows check karna
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Dataset ki information
print("\nDataset Information:")
df.info()
# STEP 4: Customer Churn Analysis

# Total customers
total_customers = len(df)

# Bank chhodne wale customers
churned_customers = df["Exited"].sum()

# Bank mein rehne wale customers
retained_customers = total_customers - churned_customers

# Churn percentage
churn_rate = (churned_customers / total_customers) * 100

# Results display
print("\nCUSTOMER CHURN ANALYSIS")

print("Total Customers:", total_customers)

print("Churned Customers:", churned_customers)

print("Retained Customers:", retained_customers)

print("Churn Rate:", round(churn_rate, 2), "%")
# STEP 5: Active vs Inactive Customer Analysis

# Active aur inactive customers count
activity_count = df["IsActiveMember"].value_counts()

print("\nACTIVE VS INACTIVE CUSTOMERS")
print(activity_count)

# Active aur inactive customers ka churn rate
activity_churn = df.groupby("IsActiveMember")["Exited"].mean() * 100

print("\nCHURN RATE BY ACTIVITY STATUS")
print(activity_churn)

# Easy labels ke saath results
print("\nCUSTOMER ENGAGEMENT RESULTS")

print(
    "Inactive Customers Churn Rate:",
    round(activity_churn.get(0, 0), 2),
    "%"
)

print(
    "Active Customers Churn Rate:",
    round(activity_churn.get(1, 0), 2),
    "%"
)
# STEP 6: Product Utilization Analysis

# Number of products ke according customer count
product_count = df["NumOfProducts"].value_counts().sort_index()

print("\nCUSTOMERS BY NUMBER OF PRODUCTS")
print(product_count)

# Number of products ke according churn rate
product_churn = (
    df.groupby("NumOfProducts")["Exited"].mean() * 100
)

print("\nCHURN RATE BY NUMBER OF PRODUCTS")
print(product_churn.round(2))

# Single product vs multiple products
df["ProductGroup"] = df["NumOfProducts"].apply(
    lambda x: "Single Product" if x == 1 else "Multiple Products"
)

product_group_churn = (
    df.groupby("ProductGroup")["Exited"].agg(
        Total_Customers="count",
        Churn_Rate="mean"
    )
)

product_group_churn["Churn_Rate"] *= 100

print("\nSINGLE VS MULTIPLE PRODUCT ANALYSIS")
print(product_group_churn.round(2))
# STEP 7: High-Value Disengaged Customer Analysis

# Top 25% balance wale customers ka threshold
high_balance_threshold = df["Balance"].quantile(0.75)

print("\nHIGH BALANCE THRESHOLD:")
print(round(high_balance_threshold, 2))

# High balance customers
high_balance_customers = df[
    df["Balance"] >= high_balance_threshold
]

print("\nTOTAL HIGH BALANCE CUSTOMERS:")
print(len(high_balance_customers))

# High balance aur inactive customers
high_value_inactive = df[
    (df["Balance"] >= high_balance_threshold) &
    (df["IsActiveMember"] == 0)
]

print("\nHIGH VALUE INACTIVE CUSTOMERS:")
print(len(high_value_inactive))

# Inactive high balance customers ka churn rate
if len(high_value_inactive) > 0:
    high_value_churn = high_value_inactive["Exited"].mean() * 100
else:
    high_value_churn = 0

print("\nHIGH VALUE INACTIVE CHURN RATE:")
print(round(high_value_churn, 2), "%")

# High balance disengagement percentage
if len(high_balance_customers) > 0:
    disengagement_rate = (
        len(high_value_inactive) / len(high_balance_customers)
    ) * 100
else:
    disengagement_rate = 0

print("\nHIGH BALANCE DISENGAGEMENT RATE:")
print(round(disengagement_rate, 2), "%")
# STEP 8: Relationship Strength Scoring

# Customer activity score
df["ActivityScore"] = df["IsActiveMember"] * 50

# Product utilization score
df["ProductScore"] = (
    df["NumOfProducts"] / df["NumOfProducts"].max()
) * 40

# Credit card ownership score
df["CardScore"] = df["HasCrCard"] * 10

# Total relationship strength score
df["RelationshipStrengthScore"] = (
    df["ActivityScore"] +
    df["ProductScore"] +
    df["CardScore"]
)

# Customers ko relationship tiers mein divide karna
def relationship_category(score):
    if score >= 70:
        return "Strong"
    elif score >= 40:
        return "Moderate"
    else:
        return "Weak"

df["RelationshipTier"] = df[
    "RelationshipStrengthScore"
].apply(relationship_category)

# Relationship category wise customer count
print("\nRELATIONSHIP STRENGTH DISTRIBUTION")
print(df["RelationshipTier"].value_counts())

# Relationship category wise churn rate
relationship_churn = (
    df.groupby("RelationshipTier")["Exited"].mean() * 100
)

print("\nCHURN RATE BY RELATIONSHIP STRENGTH")
print(relationship_churn.round(2))
# STEP 9: Data Visualization

import matplotlib.pyplot as plt
import seaborn as sns
import os

# Graphs save karne ke liye folder
os.makedirs("outputs", exist_ok=True)

sns.set_style("whitegrid")

# GRAPH 1: Customer Churn Distribution
plt.figure(figsize=(6, 4))

sns.countplot(
    data=df,
    x="Exited"
)

plt.title("Customer Churn Distribution")
plt.xlabel("Exited (0 = Retained, 1 = Churned)")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("outputs/churn_distribution.png")
plt.close()

# GRAPH 2: Engagement vs Churn
plt.figure(figsize=(6, 4))

sns.barplot(
    data=df,
    x="IsActiveMember",
    y="Exited",
    errorbar=None
)

plt.title("Customer Engagement vs Churn")
plt.xlabel("Activity (0 = Inactive, 1 = Active)")
plt.ylabel("Churn Rate")

plt.tight_layout()
plt.savefig("outputs/engagement_churn.png")
plt.close()

# GRAPH 3: Product Utilization vs Churn
plt.figure(figsize=(6, 4))

sns.barplot(
    data=df,
    x="NumOfProducts",
    y="Exited",
    errorbar=None
)

plt.title("Product Utilization vs Churn")
plt.xlabel("Number of Products")
plt.ylabel("Churn Rate")

plt.tight_layout()
plt.savefig("outputs/product_churn.png")
plt.close()

# GRAPH 4: Relationship Strength vs Churn
plt.figure(figsize=(6, 4))

sns.barplot(
    data=df,
    x="RelationshipTier",
    y="Exited",
    errorbar=None
)

plt.title("Relationship Strength vs Churn")
plt.xlabel("Relationship Tier")
plt.ylabel("Churn Rate")

plt.tight_layout()
plt.savefig("outputs/relationship_churn.png")
plt.close()

print("\nAll graphs saved successfully!")
# STEP 13: Retention KPIs

# Engagement Retention Ratio
active_retention = (
    1 - df[df["IsActiveMember"] == 1]["Exited"].mean()
)

inactive_retention = (
    1 - df[df["IsActiveMember"] == 0]["Exited"].mean()
)

engagement_retention_ratio = (
    active_retention / inactive_retention
)

# Product Depth Index
product_depth_index = df["NumOfProducts"].mean()

# Credit Card Stickiness Score
card_retention = (
    1 - df[df["HasCrCard"] == 1]["Exited"].mean()
)

no_card_retention = (
    1 - df[df["HasCrCard"] == 0]["Exited"].mean()
)

credit_card_stickiness = (
    card_retention - no_card_retention
) * 100

# Relationship Strength Index
relationship_strength_index = (
    df["RelationshipStrengthScore"].mean()
)

print("\nRETENTION KPI RESULTS")

print(
    "Engagement Retention Ratio:",
     round(engagement_retention_ratio, 2)
)

print(
    "Product Depth Index:",
    round(product_depth_index, 2)
)

print(
    "High-Balance Disengagement Rate:",
    round(disengagement_rate, 2),
    "%"
)

print(
    "Credit Card Stickiness Score:",
    round(credit_card_stickiness, 2),
    "percentage points"
)

print(
    "Relationship Strength Index:",
    round(relationship_strength_index, 2)
)