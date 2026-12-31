import streamlit as st
import pandas as pd

# Page settings
st.set_page_config(
    page_title="Customer Retention Dashboard",
    page_icon="🏦",
    layout="wide"
)

# Dashboard title
st.title("🏦 Customer Engagement & Retention Dashboard")

# Dataset load
df = pd.read_csv("European_Bank.csv")

# Sidebar filters
st.sidebar.header("Customer Filters")

activity_filter = st.sidebar.selectbox(
    "Customer Activity",
    ["All", "Active", "Inactive"]
)

product_filter = st.sidebar.slider(
    "Number of Products",
    int(df["NumOfProducts"].min()),
    int(df["NumOfProducts"].max()),
    (
        int(df["NumOfProducts"].min()),
        int(df["NumOfProducts"].max())
    )
)

# Balance filter
balance_filter = st.sidebar.number_input(
    "Minimum Account Balance",
    min_value=0.0,
    max_value=float(df["Balance"].max()),
    value=0.0
)

# Salary filter
salary_filter = st.sidebar.number_input(
    "Minimum Estimated Salary",
    min_value=0.0,
    max_value=float(df["EstimatedSalary"].max()),
    value=0.0
)
# Apply filters
filtered_df = df.copy()

if activity_filter == "Active":
    filtered_df = filtered_df[
        filtered_df["IsActiveMember"] == 1
    ]

elif activity_filter == "Inactive":
    filtered_df = filtered_df[
        filtered_df["IsActiveMember"] == 0
    ]

filtered_df = filtered_df[
    filtered_df["NumOfProducts"].between(
        product_filter[0],
        product_filter[1]
    )
]

# Apply balance and salary filters
filtered_df = filtered_df[
    (filtered_df["Balance"] >= balance_filter) &
    (filtered_df["EstimatedSalary"] >= salary_filter)
]
# Main KPIs
total_customers = len(filtered_df)
churned_customers = filtered_df["Exited"].sum()

if total_customers > 0:
    churn_rate = (
        churned_customers / total_customers
    ) * 100
else:
    churn_rate = 0

retention_rate = 100 - churn_rate

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", total_customers)
col2.metric("Churned Customers", churned_customers)
col3.metric("Churn Rate", f"{churn_rate:.2f}%")
col4.metric("Retention Rate", f"{retention_rate:.2f}%")

st.divider()

# Engagement analysis
st.subheader("Customer Engagement vs Churn")

engagement_churn = (
    filtered_df.groupby("IsActiveMember")["Exited"]
    .mean() * 100
)

st.bar_chart(engagement_churn)

st.divider()

# Product utilization
st.subheader("Product Utilization vs Churn")

product_churn = (
    filtered_df.groupby("NumOfProducts")["Exited"]
    .mean() * 100
)

st.bar_chart(product_churn)

st.divider()

# High value inactive customers
st.subheader("High-Value Disengaged Customers")

threshold = df["Balance"].quantile(0.75)

high_value = filtered_df[
    (filtered_df["Balance"] >= threshold) &
    (filtered_df["IsActiveMember"] == 0)
]

st.metric(
    "High-Value Inactive Customers",
    len(high_value)
)

st.dataframe(high_value)

st.divider()

# Relationship strength score
st.subheader("Relationship Strength Analysis")

filtered_df = filtered_df.copy()

filtered_df["RelationshipStrengthScore"] = (
    filtered_df["IsActiveMember"] * 50 +
    (filtered_df["NumOfProducts"] /
     df["NumOfProducts"].max()) * 40 +
    filtered_df["HasCrCard"] * 10
)

def relationship_category(score):
    if score >= 70:
        return "Strong"
    elif score >= 40:
        return "Moderate"
    else:
        return "Weak"

filtered_df["RelationshipTier"] = (
    filtered_df["RelationshipStrengthScore"]
    .apply(relationship_category)
)

relationship_churn = (
    filtered_df.groupby("RelationshipTier")["Exited"]
    .mean() * 100
)

st.bar_chart(relationship_churn)

st.success("Dashboard loaded successfully!")