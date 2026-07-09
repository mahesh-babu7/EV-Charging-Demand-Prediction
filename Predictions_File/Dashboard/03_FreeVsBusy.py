import streamlit as st
import pandas as pd

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="EV Station Availability",
    page_icon="🔌",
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
    return pd.read_csv(r"D:\EV_Charge\Predictions_File\Data\Processed\05_ev_station_free_busy_prediction.csv")

df = load_data()

# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
    <h1 style="text-align:center;">🔌 EV Charging Station Availability</h1>
    <p style="text-align:center; color:gray;">
    Next-Hour FREE / BUSY Prediction for EV Users
    </p>
    """,
    unsafe_allow_html=True
)

# -------------------------------------------------
# SIDEBAR – LOCATION FILTERING
# -------------------------------------------------
st.sidebar.title("📍 Location Filters")

location_keyword = st.sidebar.text_input(
    "Search Location / Area",
    placeholder="e.g. Indiranagar"
)

filtered_df = df.copy()
if location_keyword:
    filtered_df = filtered_df[
        filtered_df["address"]
        .astype(str)
        .str.contains(location_keyword, case=False, na=False)
    ]

if filtered_df.empty:
    st.sidebar.warning("⚠️ No stations found for this location.")
    st.stop()

selected_station = st.sidebar.selectbox(
    "Select Charging Station",
    sorted(filtered_df["station_name"].unique())
)

# -----------------------------
# Selected Station Row
# -----------------------------
station_row = filtered_df[
    filtered_df["station_name"] == selected_station
].iloc[0]

# -----------------------------
# Extract SCALAR VALUES ONLY
# -----------------------------
energy = float(station_row["predicted_energy_kWh"])
slots = int(station_row["charging_slots"])
status = station_row["station_status_next_hour"]
address = station_row["address"]

# -----------------------------
# STATUS DISPLAY
# -----------------------------
st.subheader("🚦 Next-Hour Station Status")

if status == "FREE":
    st.success("🟢 STATION IS FREE")
else:
    st.error("🔴 STATION IS BUSY")

# -----------------------------
# KPI CARDS (CORRECT TYPES)
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("🔋 Predicted Energy (kWh)", f"{energy:.2f}")
col2.metric("🔌 Charging Slots", slots)
col3.metric(
    "📍 Location",
    location_keyword if location_keyword else "All Locations"
)

# -----------------------------
# Address
# -----------------------------
st.info(f"📌 Address: {address}")

# -----------------------------
# Matching Stations Table
# -----------------------------
st.subheader("📊 Matching Stations")

def status_icon(val):
    return "🟢 FREE" if val == "FREE" else "🔴 BUSY"

table_df = filtered_df[
    ["station_name", "hour","charging_slots", "predicted_energy_kWh", "station_status_next_hour"]
].copy()

table_df["Status"] = table_df["station_status_next_hour"].apply(status_icon)

st.dataframe(
    table_df[["station_name", "hour", "predicted_energy_kWh", "Status"]],
    use_container_width=True
)

# -----------------------------
# Footer
# -----------------------------
st.markdown(
    """
    <hr>
    <p style="text-align:center; color:gray;">
    EV Charging Availability Dashboard • FREE vs BUSY Prediction
    </p>
    """,
    unsafe_allow_html=True
)
