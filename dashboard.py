
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Stock Portfolio Tracker Pro",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Stock Portfolio Tracker Pro")
st.write("Professional Portfolio Dashboard")

if os.path.exists("stocks.csv"):
    df = pd.read_csv("stocks.csv")

    if not df.empty:
        df["Investment"] = df["quantity"] * df["purchase_price"]
        df["Current Value"] = df["quantity"] * df["current_price"]
        df["Profit/Loss"] = df["Current Value"] - df["Investment"]

        grouped = df.groupby("company", as_index=False).agg({
            "quantity": "sum",
            "Investment": "sum",
            "Current Value": "sum",
            "Profit/Loss": "sum"
        })

        grouped["Average Purchase Price"] = (
            grouped["Investment"] / grouped["quantity"]
        )
        grouped["Average Current Price"] = (
            grouped["Current Value"] / grouped["quantity"]
        )

        st.subheader("🔍 Search & Filter")

        search = st.text_input("Search company name")

        companies = ["All Companies"] + sorted(
            grouped["company"].unique().tolist()
        )

        selected_company = st.selectbox(
            "Filter by Company", companies
        )

        filtered = grouped.copy()

        if search:
            filtered = filtered[
                filtered["company"].str.contains(
                    search, case=False, na=False
                )
            ]

        if selected_company != "All Companies":
            filtered = filtered[
                filtered["company"] == selected_company
            ]

        total_investment = filtered["Investment"].sum()
        current_value = filtered["Current Value"].sum()
        profit_loss = filtered["Profit/Loss"].sum()

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Investment", f"₹{total_investment:,.2f}")
        col2.metric("Current Value", f"₹{current_value:,.2f}")
        col3.metric("Profit / Loss", f"₹{profit_loss:,.2f}")

        st.subheader("Your Stock Portfolio")
        st.dataframe(filtered, use_container_width=True, hide_index=True)

        st.subheader("Investment Distribution")
        st.bar_chart(filtered.set_index("company")["Investment"])

        st.subheader("Profit / Loss by Company")
        st.bar_chart(filtered.set_index("company")["Profit/Loss"])

    else:
        st.info("Your portfolio is empty.")
else:
    st.warning("stocks.csv not found. Run main.py first.")
