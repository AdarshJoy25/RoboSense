import csv
import random
import time
from datetime import datetime
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

from sensor import get_sensor_data

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="RoboSense | Smart Sensor Dashboard",
    page_icon="🤖",
    layout="wide",
)

PROJECT_DIR = Path(__file__).resolve().parent
CSV_FILE = PROJECT_DIR / "sensor_data.csv"
REFRESH_SECONDS = 5
MAX_HISTORY = 50


# ---------------- CSV LOGGING ----------------
def save_to_csv(reading):
    """Append one sensor reading to the CSV file."""
    file_exists = CSV_FILE.exists()

    with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists or CSV_FILE.stat().st_size == 0:
            writer.writerow(["Time", "Temperature_C", "Humidity_Percent", "Distance_cm"])

        writer.writerow([
            reading["time"],
            reading["temperature"],
            reading["humidity"],
            reading["distance"],
        ])


# ---------------- DESIGN ----------------
st.markdown(
    """
    <style>
    .stApp { background: #0e1117; }
    .hero {
        padding: 8px 0 18px 0;
    }
    .hero h1 {
        font-size: 2.55rem;
        font-weight: 800;
        margin-bottom: 0;
        color: #f4f7fb;
    }
    .hero p {
        color: #aab6c5;
        font-size: 1rem;
        margin-top: 5px;
    }
    .metric-card {
        background: linear-gradient(135deg, #1c293b, #17202c);
        border: 1px solid #34445a;
        border-radius: 14px;
        padding: 20px 22px;
        min-height: 112px;
    }
    .metric-label { color: #b7c3d2; font-size: 0.95rem; }
    .metric-value {
        color: #ffffff;
        font-size: 2rem;
        font-weight: 750;
        margin-top: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <h1>🤖 RoboSense</h1>
      <p>Smart Sensor Monitoring Dashboard · Robotics &amp; Automation</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption(
    f"Demo mode · Simulated sensor readings · Automatic refresh every {REFRESH_SECONDS} seconds"
)

# ---------------- SESSION HISTORY ----------------
if "history" not in st.session_state:
    st.session_state.history = []


def collect_reading():
    reading = get_sensor_data()
    reading["time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    save_to_csv(reading)
    st.session_state.history.append(reading)

    if len(st.session_state.history) > MAX_HISTORY:
        st.session_state.history = st.session_state.history[-MAX_HISTORY:]


# Collect the first reading, then one per page refresh.
collect_reading()

# Manual reading button
if st.button("🔄 Take an extra reading", type="primary"):
    collect_reading()

latest = st.session_state.history[-1]

# ---------------- METRIC CARDS ----------------
st.subheader("📊 Live Sensor Readings")
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">🌡️ Temperature</div>'
        f'<div class="metric-value">{latest["temperature"]:.2f} °C</div></div>',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">💧 Humidity</div>'
        f'<div class="metric-value">{latest["humidity"]:.2f} %</div></div>',
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">📏 Distance</div>'
        f'<div class="metric-value">{latest["distance"]:.2f} cm</div></div>',
        unsafe_allow_html=True,
    )

# ---------------- STATUS ALERTS ----------------
st.subheader("🚦 Sensor Status")
s1, s2, s3 = st.columns(3)

with s1:
    if latest["temperature"] >= 35:
        st.error("🔥 High temperature warning")
    else:
        st.success("Temperature normal")

with s2:
    if latest["humidity"] >= 80:
        st.warning("⚠️ High humidity warning")
    else:
        st.success("Humidity normal")

with s3:
    if latest["distance"] <= 20:
        st.error("🚨 Obstacle detected nearby")
    else:
        st.success("Distance normal")

# ---------------- GRAPHS ----------------
st.subheader("📈 Sensor Monitoring Graphs")
times = [item["time"].split(" ")[-1] for item in st.session_state.history]

def make_chart(values, title, y_title):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=times,
            y=values,
            mode="lines+markers",
            name=y_title,
            line={"width": 3},
            marker={"size": 7},
        )
    )
    fig.update_layout(
        title=title,
        xaxis_title="Time",
        yaxis_title=y_title,
        template="plotly_dark",
        height=320,
        margin={"l": 20, "r": 20, "t": 55, "b": 25},
    )
    return fig

g1, g2 = st.columns(2)
with g1:
    st.plotly_chart(
        make_chart(
            [item["temperature"] for item in st.session_state.history],
            "🌡️ Temperature History",
            "Temperature (°C)",
        ),
        width="stretch",
        config={"displayModeBar": False},
    )
with g2:
    st.plotly_chart(
        make_chart(
            [item["humidity"] for item in st.session_state.history],
            "💧 Humidity History",
            "Humidity (%)",
        ),
        width="stretch",
        config={"displayModeBar": False},
    )

st.plotly_chart(
    make_chart(
        [item["distance"] for item in st.session_state.history],
        "📏 Distance History",
        "Distance (cm)",
    ),
    width="stretch",
    config={"displayModeBar": False},
)

# ---------------- HISTORY ----------------
st.subheader("📋 Recent Sensor History")
for reading in reversed(st.session_state.history):
    with st.container(border=True):
        t, temp, hum, dist = st.columns(4)
        t.write(f"🕒 {reading['time']}")
        temp.write(f"🌡️ {reading['temperature']:.2f} °C")
        hum.write(f"💧 {reading['humidity']:.2f} %")
        dist.write(f"📏 {reading['distance']:.2f} cm")

# ---------------- CSV DOWNLOAD ----------------
st.subheader("💾 Data Logging")
if CSV_FILE.exists():
    csv_bytes = CSV_FILE.read_bytes()
    st.download_button(
        "📥 Download sensor_data.csv",
        data=csv_bytes,
        file_name="sensor_data.csv",
        mime="text/csv",
    )
    st.caption(f"CSV log saved in the project folder: {CSV_FILE.name}")
else:
    st.info("The CSV file will be created after the first sensor reading.")

st.divider()
st.caption("RoboSense · Built with Python, Streamlit and Plotly")

# ---------------- AUTO REFRESH ----------------
time.sleep(REFRESH_SECONDS)
st.rerun()
