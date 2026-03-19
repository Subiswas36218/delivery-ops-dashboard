import streamlit as st
import websocket
import json
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="🚚 Delivery Ops Dashboard", layout="wide")

st.title("🚚 Real-Time Delivery Operations Dashboard")

# 🔹 Layout placeholders
kpi1, kpi2, kpi3 = st.columns(3)
chart_placeholder = st.empty()
table_placeholder = st.empty()

# Store latest data
latest_data = {}

def render_dashboard(data):
    df = pd.DataFrame.from_dict(data, orient='index')
    df.index.name = "City"
    df.reset_index(inplace=True)

    # KPIs
    total_deliveries = df["deliveries"].sum()
    avg_delay = df["avg_delay"].mean()
    active_cities = len(df)

    kpi1.metric("📦 Total Deliveries", int(total_deliveries))
    kpi2.metric("⏱ Avg Delay", f"{avg_delay:.2f} min")
    kpi3.metric("🌍 Active Cities", active_cities)

    # Charts
    chart_placeholder.subheader("📊 Deliveries by City")
    chart_placeholder.bar_chart(df.set_index("City")["deliveries"])

    # Table
    table_placeholder.subheader("📋 Live Metrics Table")
    table_placeholder.dataframe(df, use_container_width=True)


def on_message(ws, message):
    global latest_data
    latest_data = json.loads(message)
    render_dashboard(latest_data)


# WebSocket connection
ws = websocket.WebSocketApp(
    "ws://localhost:6789",
    on_message=on_message
)

# Run WebSocket
ws.run_forever()