
import streamlit as st
import pandas as pd
import plotly.express as px
import mysql.connector

st.set_page_config(
    page_title="Advanced Sales Analytics",
    page_icon="🚗",
    layout="wide"
)

st.title("Advanced Sales Analytics")
st.subheader("Car Sales and Inventory Analysis")
st.divider()


@st.cache_resource
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        database="Advanced_Sales_Analytics"
    )


try:
    connection = get_connection()

    sales_query = """
        SELECT
            s.sale_id,
            s.vehicle_id,
            s.branch_id,
            s.sale_date,
            s.selling_price,
            s.profit,
            v.product_name
        FROM Sales s
        JOIN Vehicles v
        ON s.vehicle_id = v.vehicle_id
    """

    sales_data = pd.read_sql_query(
        sales_query,
        connection
    )

    branch_query = """
        SELECT
            s.branch_id,
            b.branch_name,
            s.selling_price,
            s.profit
        FROM Sales s
        JOIN Branches b
        ON s.branch_id = b.branch_id
    """

    branch_data = pd.read_sql_query(
        branch_query,
        connection
    )

    inventory_query = """
        SELECT *
        FROM Inventory
    """

    inventory_data = pd.read_sql_query(
        inventory_query,
        connection
    )

    sales_data["sale_date"] = pd.to_datetime(
        sales_data["sale_date"]
    )

    sales_data["year"] = sales_data["sale_date"].dt.year

    st.sidebar.title("Dashboard Filters")

    selected_year = st.sidebar.selectbox(
        "Select Year",
        ["All Years", 2024, 2025]
    )

    if selected_year != "All Years":
        filtered_sales = sales_data[
            sales_data["year"] == selected_year
        ]
    else:
        filtered_sales = sales_data.copy()

    total_sales = filtered_sales["selling_price"].sum()
    total_profit = filtered_sales["profit"].sum()
    total_vehicles = filtered_sales["sale_id"].nunique()

    available_stock = (
        inventory_data["status"] == "Available"
    ).sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", f"{total_sales:,.0f} SAR")
    col2.metric("Total Profit", f"{total_profit:,.0f} SAR")
    col3.metric("Vehicles Sold", f"{total_vehicles:,}")
    col4.metric("Available Stock", f"{available_stock:,}")

    st.divider()

    st.subheader("Monthly Sales Analysis")

    if not filtered_sales.empty:

        monthly_sales = (
            filtered_sales
            .groupby(filtered_sales["sale_date"].dt.to_period("M"))
            ["selling_price"]
            .sum()
            .reset_index()
        )

        monthly_sales["sale_date"] = (
            monthly_sales["sale_date"].astype(str)
        )

        fig1 = px.line(
            monthly_sales,
            x="sale_date",
            y="selling_price",
            markers=True,
            title="Monthly Sales Trend"
        )

        st.plotly_chart(fig1, use_container_width=True)

    else:
        st.info("No sales data available for this year.")

    st.divider()

    st.subheader("Sales by Car Model")

    if not filtered_sales.empty:

        model_sales = (
            filtered_sales
            .groupby("product_name")["selling_price"]
            .sum()
            .reset_index()
            .sort_values("selling_price", ascending=False)
            .head(10)
        )

        fig2 = px.bar(
            model_sales,
            x="product_name",
            y="selling_price",
            color="selling_price",
            title="Top 10 Car Models by Sales"
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    st.subheader("Sales by Branch")

    if not filtered_sales.empty:

        branch_sales = (
            filtered_sales
            .groupby("branch_id")["selling_price"]
            .sum()
            .reset_index()
            .merge(
                branch_data[["branch_id", "branch_name"]].drop_duplicates(),
                on="branch_id"
            )
            .sort_values("selling_price", ascending=False)
        )

        fig3 = px.bar(
            branch_sales,
            x="branch_name",
            y="selling_price",
            color="selling_price",
            title="Sales Performance by Branch"
        )

        st.plotly_chart(fig3, use_container_width=True)

    st.divider()

    st.subheader("Sales Details")

    st.dataframe(
        filtered_sales,
        use_container_width=True
    )

    st.caption("Advanced Sales Analytics | Data Source: MySQL")

except Exception as error:
    st.error(f"An error occurred: {error}")
