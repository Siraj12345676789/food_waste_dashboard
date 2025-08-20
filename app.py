import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# -----------------------------
# Database Connection
# -----------------------------
def get_data(query):
    conn = sqlite3.connect("food_waste.db")
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

# -----------------------------
# Dashboard UI
# -----------------------------
st.set_page_config(page_title="Food Waste Management Dashboard", layout="wide")

st.title("📊 Food Waste Management Dashboard")
st.markdown("This dashboard visualizes Providers, Receivers, Food Listings, and Claims data.")

# -----------------------------
# Providers Section
# -----------------------------
st.header("🏢 Providers Analysis")

col1, col2 = st.columns(2)

with col1:
    df_providers_type = get_data("SELECT Type, COUNT(*) as count FROM providers GROUP BY Type;")
    st.subheader("Providers by Type")
    st.dataframe(df_providers_type)
    fig1 = px.pie(df_providers_type, names="Type", values="count", title="Providers Type Distribution")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    df_providers_city = get_data("SELECT City, COUNT(*) as count FROM providers GROUP BY City;")
    st.subheader("Providers by City")
    st.dataframe(df_providers_city)
    fig2 = px.bar(df_providers_city, x="City", y="count", title="Providers City-wise", text="count")
    st.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# Receivers Section
# -----------------------------
st.header("🙋 Receivers Analysis")

col3, col4 = st.columns(2)

with col3:
    df_receivers_type = get_data("SELECT Type, COUNT(*) as count FROM receivers GROUP BY Type;")
    st.subheader("Receivers by Type")
    st.dataframe(df_receivers_type)
    fig3 = px.pie(df_receivers_type, names="Type", values="count", title="Receivers Type Distribution")
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    df_receivers_city = get_data("SELECT City, COUNT(*) as count FROM receivers GROUP BY City;")
    st.subheader("Receivers by City")
    st.dataframe(df_receivers_city)
    fig4 = px.bar(df_receivers_city, x="City", y="count", title="Receivers City-wise", text="count")
    st.plotly_chart(fig4, use_container_width=True)

# -----------------------------
# Food Listings Section
# -----------------------------
st.header("🍲 Food Listings Analysis")

col5, col6 = st.columns(2)

with col5:
    df_food_type = get_data("SELECT Food_Type, COUNT(*) as count FROM food_listings GROUP BY Food_Type;")
    st.subheader("Food by Type")
    st.dataframe(df_food_type)
    fig5 = px.bar(df_food_type, x="Food_Type", y="count", title="Food Type Distribution", text="count")
    st.plotly_chart(fig5, use_container_width=True)

with col6:
    df_meal_type = get_data("SELECT Meal_Type, COUNT(*) as count FROM food_listings GROUP BY Meal_Type;")
    st.subheader("Meal Type Distribution")
    st.dataframe(df_meal_type)
    fig6 = px.pie(df_meal_type, names="Meal_Type", values="count", title="Meal Type Distribution")
    st.plotly_chart(fig6, use_container_width=True)

# -----------------------------
# Claims Section
# -----------------------------
st.header("📦 Claims Analysis")

col7, col8 = st.columns(2)

with col7:
    df_claims_status = get_data("SELECT Status, COUNT(*) as count FROM claims GROUP BY Status;")
    st.subheader("Claims by Status")
    st.dataframe(df_claims_status)
    fig7 = px.bar(df_claims_status, x="Status", y="count", title="Claims Status Distribution", text="count")
    st.plotly_chart(fig7, use_container_width=True)

with col8:
    df_claims_timeline = get_data("SELECT DATE(Timestamp) as date, COUNT(*) as count FROM claims GROUP BY DATE(Timestamp);")
    st.subheader("Claims Timeline")
    st.dataframe(df_claims_timeline)
    fig8 = px.line(df_claims_timeline, x="date", y="count", title="Claims Over Time", markers=True)
    st.plotly_chart(fig8, use_container_width=True)

st.success("✅ Dashboard loaded successfully!")
