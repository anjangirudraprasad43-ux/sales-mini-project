
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Sales Demonstration",
    layout="wide"
)

st.title("Sales Analytics Dashboard")

# Sidebar inputs
min_sales = st.sidebar.number_input(
    "Minimum Sales",
    min_value=1000,
    value=5000,
    key="min_sales"
)

max_sales = st.sidebar.number_input(
    "Maximum Sales",
    min_value=min_sales,
    value=max(50000, min_sales),
    key="max_sales"
)

min_profit = st.sidebar.number_input(
    "Minimum Profit",
    min_value=1000,
    value=2000,
    key="min_profit"
)

max_profit = st.sidebar.number_input(
    "Maximum Profit",
    min_value=min_profit,
    value=max(5000, min_profit),
    key="max_profit"
)

# Generate dataset button
generate_dataset = st.sidebar.button(
    "Generate Dataset",
    key="generate_sales_dataset"
)

if generate_dataset:

    # Generate random data
    np.random.seed(10)

    months = [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]

    df = pd.DataFrame({
        "Month": months,
        "Sales": np.random.randint(min_sales, max_sales + 1, 12),
        "Profit": np.random.randint(min_profit, max_profit + 1, 12),
        "Orders": np.random.randint(100, 1000, 12),
        "Customers": np.random.randint(50, 500, 12)
    })

    # Calculate profit margin
    df["Profit_Margin"] = (
        df["Profit"] / df["Sales"]
    ) * 100

    # Display dataset
    st.subheader("Generated Data")
    st.dataframe(df)

    # Basic calculations
    st.header("Basic Calculations")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Average Sales",
        round(df["Sales"].mean(), 2)
    )

    col2.metric(
        "Average Profit",
        round(df["Profit"].mean(), 2)
    )

    col3.metric(
        "Total Sales",
        df["Sales"].sum()
    )

    col4.metric(
        "Total Profit",
        df["Profit"].sum()
    )

    # Summary statistics
    st.subheader("Data Summary")
    st.write(df.describe())

    # Sales distribution
    st.subheader("Sales Distribution")

    fig, ax = plt.subplots()

    ax.hist(df["Sales"], bins=10)
    ax.set_title("Sales Distribution")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Frequency")

    st.pyplot(fig)

    # Profit distribution
    st.subheader("Profit Distribution")

    fig, ax = plt.subplots()

    ax.hist(df["Profit"], bins=10)
    ax.set_title("Profit Distribution")
    ax.set_xlabel("Profit")
    ax.set_ylabel("Frequency")

    st.pyplot(fig)

    # Monthly sales trend
    st.subheader("Monthly Sales Trend")

    fig, ax = plt.subplots()

    ax.plot(
        df["Month"],
        df["Sales"],
        marker="o"
    )

    ax.set_title("Monthly Sales Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales")
    ax.grid(True)

    st.pyplot(fig)

    # Correlation heatmap
    st.subheader("Correlation Heatmap")

    fig, ax = plt.subplots(figsize=(8, 4))

    sns.heatmap(
        df.select_dtypes(include=np.number).corr(),
        annot=True,
        cmap="Blues",
        ax=ax
    )

    ax.set_title("Sales Correlation Heatmap")

    st.pyplot(fig)


    st.subheader("Sales vs Profit Interactive Line Plot")

    fig = px.line(
        df,
        x="Month",
        y=["Sales", "Profit"],
        markers=True,
        title="Sales and Profit Trend"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.info("Select the sidebar button to generate your sales dataset.")





