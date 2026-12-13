import streamlit as st
import pandas as pd
import plotly.express as px
import os

# Page Configuration
st.set_page_config(page_title="PhonePe Pulse Data Visualization", layout="wide")

st.title("📱 PhonePe Pulse Data Visualization & Exploration")
st.markdown("Interactive Geo-Visualization Dashboard for Analyzing PhonePe Transactions and User Metrics")

# ---------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------
@st.cache_data
def load_data():
    # Path to your data folder
    data_path = os.path.join("..", "data")
    
    # Example placeholder structure - replace/adjust CSV file names based on your data files
    try:
        df_trans = pd.read_csv(os.path.join(data_path, "aggregated_transaction.csv"))
        df_user = pd.read_csv(os.path.join(data_path, "aggregated_user.csv"))
        return df_trans, df_user
    except Exception as e:
        st.warning("Please ensure your dataset CSV files are placed in the 'data/' folder.")
        return None, None

df_trans, df_user = load_data()

# ---------------------------------------------------------
# 2. SIDEBAR - 10 DYNAMIC DROPDOWN FILTERS
# ---------------------------------------------------------
st.sidebar.header("🎛️ Filter Options (10 Dropdowns)")

# Dummy/Default fallback options if data files are not loaded yet
years = [2018, 2019, 2020, 2021, 2022, 2023]
quarters = ["Q1", "Q2", "Q3", "Q4"]
states = ["All", "Karnataka", "Maharashtra", "Tamil Nadu", "Delhi", "Gujarat", "Uttar Pradesh"]
categories = ["All", "Peer-to-peer payments", "Merchant payments", "Recharge & bill payments", "Financial Services"]
metric_types = ["Transaction Amount", "Transaction Count"]
top_n_options = [5, 10, 15, 20]
view_modes = ["State Level", "District Level"]
user_brands = ["All", "Xiaomi", "Samsung", "Vivo", "Oppo", "Realme", "Apple"]
growth_metrics = ["Absolute Numbers", "YoY Growth (%)"]
chart_styles = ["Bar Chart", "Line Chart", "Pie Chart"]

# Filter Dropdowns
selected_year = st.sidebar.selectbox("1. Select Year", years)
selected_quarter = st.sidebar.selectbox("2. Select Quarter", quarters)
selected_state = st.sidebar.selectbox("3. Select State", states)
selected_category = st.sidebar.selectbox("4. Select Transaction Category", categories)
selected_metric = st.sidebar.selectbox("5. Select Metric Mode", metric_types)
selected_top_n = st.sidebar.selectbox("6. Top Performers Count", top_n_options)
selected_view = st.sidebar.selectbox("7. Select View Level", view_modes)
selected_brand = st.sidebar.selectbox("8. Select Mobile Brand", user_brands)
selected_growth = st.sidebar.selectbox("9. Select Growth Metric", growth_metrics)
selected_chart = st.sidebar.selectbox("10. Select Chart Type", chart_styles)

# ---------------------------------------------------------
# 3. DASHBOARD MAIN CONTENT & KPIS
# ---------------------------------------------------------
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="Total Transaction Amount", value="₹ 1,23,456 Cr", delta="12% YoY")
with col2:
    st.metric(label="Total Transaction Volume", value="4.5 Billion", delta="8% YoY")
with col3:
    st.metric(label="Registered Users", value="350 Million", delta="15% YoY")
with col4:
    st.metric(label="Avg Transaction Value", value="₹ 274", delta="2% YoY")

st.markdown("---")

# ---------------------------------------------------------
# 4. GEO-MAP & VISUALIZATIONS
# ---------------------------------------------------------
col_left, col_right = st.columns([6, 4])

with col_left:
    st.subheader(f"🗺️ State-wise Geo-Distribution ({selected_year} - {selected_quarter})")
    # Sample Geo Data Plot
    sample_geo = pd.DataFrame({
        'State': ['Karnataka', 'Maharashtra', 'Tamil Nadu', 'Delhi', 'Gujarat'],
        'Value': [50000, 75000, 42000, 60000, 38000],
        'lat': [15.3173, 19.7515, 11.1271, 28.7041, 22.2587],
        'lon': [75.7139, 75.7139, 78.6569, 77.1025, 71.1924]
    })
    fig_map = px.scatter_mapbox(
        sample_geo, lat="lat", lon="lon", size="Value", color="Value",
        hover_name="State", zoom=3, mapbox_style="carto-positron",
        title="Transaction Heatmap Across States"
    )
    st.plotly_chart(fig_map, use_container_width=True)

with col_right:
    st.subheader(f"🏆 Top {selected_top_n} Regions by {selected_metric}")
    fig_bar = px.bar(
        sample_geo.head(selected_top_n), x="Value", y="State", orientation='h',
        color="Value", color_continuous_scale="Viridis",
        title=f"Top {selected_top_n} Analysis"
    )
    st.plotly_chart(fig_bar, use_container_width=True)