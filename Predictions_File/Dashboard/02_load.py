import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="EV Charging Load Monitoring",
    page_icon="⚡",
    layout="wide"
)

st.markdown(
    """
    <style>
    .back-btn {
        display: inline-block;
        padding: 8px 18px;
        background-color: #22c55e;
        color: #ffffff !important
        border-radius: 999px;
        text-decoration: none;
        font-weight: 600;
        margin-bottom: 20px;
    }
    .back-btn:hover {
        background-color: #16a34a;
        color: #ffffff !important;   /* keep white on hover */
        text-decoration: none;
    }
    </style>
    
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Load Data
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv(r"D:\EV_Charge\Predictions_File\Data\Processed\04_all_ev_stations_24hr_load_alerts.csv")

df = load_data()

# -----------------------------
# CREATE AREA COLUMN
# -----------------------------
df["area"] = df["address"].astype(str).str.split(",").str[0].str.strip()

# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
    <h1 style='text-align: center;'>⚡ EV Charging Peak Load Dashboard</h1>
    <p style='text-align: center; color: gray;'>
    Smart Monitoring & Peak Load Alert System
    </p>
    """,
    unsafe_allow_html=True
)

# -------------------------------------------------
# SIDEBAR – LOCATION FILTERING
# -------------------------------------------------
st.sidebar.title("📍 Location Filters")

# Text-based location / area search
location_keyword = st.sidebar.text_input(
    "Search Location / Area",
    placeholder="e.g. Whitefield, Indiranagar"
)

# Start with full dataset
filtered_df = df.copy()

# Apply location filter (address-based)
if location_keyword:
    filtered_df = filtered_df[
        filtered_df["address"]
        .astype(str)
        .str.contains(location_keyword, case=False, na=False)
    ]

# Handle case: no stations found
if filtered_df.empty:
    st.sidebar.warning("⚠️ No stations found for this location.")
    st.stop()

# Station selection (updates dynamically)
selected_station = st.sidebar.selectbox(
    "🔌 Select Charging Station",
    sorted(filtered_df["station_name"].unique())
)

# Hour selection
selected_hour = st.sidebar.slider(
    "⏱ Select Hour",
    min_value=1,
    max_value=24,
    value=1
)

# -----------------------------
# FILTER DATA
# -----------------------------
station_df = filtered_df[filtered_df["station_name"] == selected_station]

# 🔧 FIX: keep only ONE row per hour
chart_df = (
    station_df
    .sort_values("hour")
    .drop_duplicates(subset=["hour"])
)

hour_df = chart_df[chart_df["hour"] == selected_hour]

# -----------------------------
# EXTRACT VALUES
# -----------------------------
energy = hour_df["predicted_energy_kWh"].values[0]
load_pct = hour_df["load_%"].values[0]
alert = hour_df["alert_status"].values[0]
capacity = hour_df["max_capacity_kWh"].values[0]

# -----------------------------
# KPI Cards
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("🔋 Predicted Energy (kWh)", f"{energy:.2f}")
col2.metric("⚡ Load (%)", f"{load_pct:.1f}%")
col3.metric("🏗 Max Capacity (kWh)", f"{capacity:.2f}")
col4.metric("🚨 Alert Status", alert)

# -----------------------------
# Alert Banner
# -----------------------------
if alert == "NORMAL":
    st.success("🟢 System operating under safe load limits.")
elif alert == "WARNING":
    st.warning("🟡 High load detected. Monitor closely.")
else:
    st.error("🔴 Critical load! Immediate action required.")

# -----------------------------
# Hourly Load Chart (FIXED)
# -----------------------------
st.subheader("📈 24-Hour Load Forecast")

fig = px.line(
    chart_df,
    x="hour",
    y="load_%",
    markers=True,
    labels={"hour": "Hour", "load_%": "Load (%)"},
)

fig.add_hline(y=70, line_dash="dash", annotation_text="Warning Threshold")
fig.add_hline(y=90, line_dash="dash", annotation_text="Critical Threshold")

st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Hourly Table (FIXED)
# -----------------------------
st.subheader("🕒 Hourly Prediction Details")

st.dataframe(
    chart_df[[
        "hour",
        "predicted_energy_kWh",
        "load_%",
        "alert_status"
    ]],
    use_container_width=True
)

# -----------------------------
# Footer
# -----------------------------
st.markdown(
    """
    <hr>
    <p style='text-align: center; color: gray;'>
    EV Smart Grid Monitoring Dashboard • Built with Streamlit
    </p>
    """,
    unsafe_allow_html=True
)
