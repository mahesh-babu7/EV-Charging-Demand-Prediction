import streamlit as st
import pandas as pd

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="New EV Station Recommendation",
    page_icon="📍",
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
    return pd.read_csv(r"D:\EV_Charge\Predictions_File\Data\Processed\06_new_ev_station_location_recommendation.csv")

df = load_data()

# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
    <h1 style="text-align:center;">📍 New EV Charging Station Recommendation</h1>
    <p style="text-align:center; color:gray;">
    Area-wise planning based on station congestion analysis
    </p>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# KPI SUMMARY
# -----------------------------
high_count = df[df["installation_priority"].str.contains("HIGH")].shape[0]
medium_count = df[df["installation_priority"].str.contains("MEDIUM")].shape[0]
low_count = df[df["installation_priority"].str.contains("LOW")].shape[0]

col1, col2, col3 = st.columns(3)

col1.metric("🔴 High Priority Areas", high_count)
col2.metric("🟡 Medium Priority Areas", medium_count)
col3.metric("🟢 Low Priority Areas", low_count)

# -----------------------------
# Priority Filter
# -----------------------------
st.subheader("🔍 Filter by Installation Priority")

priority_filter = st.selectbox(
    "Select Priority",
    ["ALL", "HIGH", "MEDIUM", "LOW"]
)

filtered_df = df.copy()

if priority_filter != "ALL":
    filtered_df = filtered_df[
        filtered_df["installation_priority"].str.contains(priority_filter)
    ]

# -----------------------------
# Color Label Function
# -----------------------------
def priority_label(value):
    if "HIGH" in value:
        return "🔴 HIGH"
    elif "MEDIUM" in value:
        return "🟡 MEDIUM"
    else:
        return "🟢 LOW"

filtered_df["Priority"] = filtered_df["installation_priority"].apply(
    priority_label
)

# -----------------------------
# Display Table
# -----------------------------
st.subheader("📊 Area-wise Recommendation")

st.dataframe(
    filtered_df[[
        "area",
        "total_stations",
        "busy_stations",
        "Priority"
    ]],
    use_container_width=True
)

# -----------------------------
# Footer
# -----------------------------
st.markdown(
    """
    <hr>
    <p style="text-align:center; color:gray;">
    EV Infrastructure Planning Dashboard • New Station Recommendation
    </p>
    """,
    unsafe_allow_html=True
)
