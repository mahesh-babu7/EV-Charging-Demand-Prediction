import streamlit as st
import pandas as pd
import plotly.graph_objects as go



# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="EV Energy Intelligence Platform",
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
        border-radius: 200px;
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

# -------------------------------------------------
# Load Data
# -------------------------------------------------
df = pd.read_csv(
    r"D:\EV_Charge\Predictions_File\Data\Processed\03_bengaluru_ev_with_energy_estimation_with_next_hour_prediction.csv"
)

# -------------------------------------------------
# UI Styling (Premium Web Feel)
# -------------------------------------------------
st.markdown("""
<style>
.main {
    background-color: #0f172a;
    color: white;
}
.hero {
    background: linear-gradient(135deg, #2563eb, #22c55e);
    padding: 35px;
    border-radius: 18px;
}
.hero h1 {
    font-size: 40px;
}
.glass {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    padding: 25px;
    border-radius: 18px;
}
.footer {
    text-align: center;
    color: #94a3b8;
    padding: 25px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.markdown("""
<div class="hero">
    <h1>⚡ EV Energy Intelligence Platform</h1>
    <p>Location-aware, AI-powered next-hour EV energy demand forecasting</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# -------------------------------------------------
# SIDEBAR – LOCATION FILTERING
# -------------------------------------------------
st.sidebar.title("📍 Location Filters")

# Location filter (address-based)
location_keyword = st.sidebar.text_input(
    "Search Location / Area",
    placeholder="e.g. Whitefield, Indiranagar"
)

filtered_df = df.copy()
if location_keyword:
    filtered_df = filtered_df[
        filtered_df["address"].str.contains(
            location_keyword, case=False, na=False
        )
    ]

station = st.sidebar.selectbox(
    "Select Charging Station",
    filtered_df["station_name"].unique()
)

st.sidebar.markdown("---")
st.sidebar.info(
    "This dashboard supports **location-based EV energy planning** "
    "and **short-term load forecasting**."
)

# -------------------------------------------------
# SELECT STATION
# -------------------------------------------------
station_df = filtered_df[filtered_df["station_name"] == station].iloc[0]

# -------------------------------------------------
# METRICS
# -------------------------------------------------
st.subheader("📌 Station Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    st.metric("🔌 Charging Slots", int(station_df["charging_slots"]))
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    st.metric(
        "⚙️ Estimated Capacity (kWh/hr)",
        round(station_df["estimated_kWh_per_hour"], 2)
    )
    st.markdown("</div>", unsafe_allow_html=True)

with c3:
    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    st.metric(
        "📈 Predicted Next-Hour Demand (kWh)",
        round(station_df["predicted_next_hour_energy_kWh"], 2)
    )
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------------------------
# UTILIZATION GAUGE (SPEEDOMETER)
# -------------------------------------------------
st.subheader("🚦 Charging Utilization Indicator")

utilization = (
    station_df["predicted_next_hour_energy_kWh"]
    / station_df["estimated_kWh_per_hour"]
) * 100

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=utilization,
    number={'suffix': "%"},
    gauge={
        'axis': {'range': [0, 120]},
        'bar': {'color': "#22c55e"},
        'steps': [
            {'range': [0, 50], 'color': "#16a34a"},
            {'range': [50, 80], 'color': "#facc15"},
            {'range': [80, 120], 'color': "#dc2626"}
        ],
        'threshold': {
            'line': {'color': "white", 'width': 4},
            'thickness': 0.75,
            'value': 85
        }
    }
))

fig.update_layout(
    paper_bgcolor="#0f172a",
    font={'color': "white"}
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# INTERPRETATION
# -------------------------------------------------
if utilization < 60:
    st.success("🟢 Low utilization – sufficient charging capacity available")
elif utilization < 85:
    st.warning("🟡 Moderate utilization – monitor demand closely")
else:
    st.error("🔴 High utilization – risk of peak load or congestion")

# -------------------------------------------------
# TABLE VIEW
# -------------------------------------------------
st.subheader("📂 Filtered Charging Stations")
st.dataframe(filtered_df[[
    "station_name",
    "charging_slots",
    "estimated_kWh_per_hour",
    "predicted_next_hour_energy_kWh"
]]
             , use_container_width=True)

# -------------------------------------------------
# FOOTER
# -------------------------------------------------
st.markdown("""
<div class="footer">
    <hr>
    ⚡ EV Energy Intelligence Platform <br>
    Real-World EV Load Forecasting & Planning System <br>
    © 2026 EV Charge
</div>
""", unsafe_allow_html=True)
