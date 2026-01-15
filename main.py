import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import time
from datetime import datetime

# --- Page Configuration ---
st.set_page_config(
    page_title="Industrial Flow Control Center",
    page_icon="🌊",
    layout="wide",
)

# --- Theme Toggle & Custom CSS ---
with st.sidebar:
    st.title("Settings")
    theme = st.radio("UI Mode", ["Dark", "Light"])
    
if theme == "Dark":
    st.markdown("""
        <style>
        [data-testid="stAppViewContainer"] { background-color: #0e1117; color: white; }
        .stMetric { background-color: #161b22; padding: 15px; border-radius: 10px; border: 1px solid #30363d; }
        </style>
        """, unsafe_allow_html=True)

# --- System State Simulation ---
if 'system_active' not in st.session_state:
    st.session_state.system_active = True

# --- Header ---
st.title("🌊 Real-Time Flow & Level Analytics")
st.markdown(f"**System Status:** {'🟢 Operational' if st.session_state.system_active else '🔴 Emergency Shutdown'}")
st.divider()

# --- Live Data Generation ---
def get_live_data():
    # Simulating a blockage: If level is high and flow is low
    level = np.random.uniform(40, 60) if st.session_state.system_active else 0
    flow = np.random.uniform(200, 250) if st.session_state.system_active else 0
    
    # Simulate a blockage signature every now and then
    is_blocked = level > 55 and flow < 210
    return level, flow, is_blocked

level, flow, blocked = get_live_data()

# --- Section 1: Live Metrics (Gauges) ---
col1, col2, col3 = st.columns(3)

with col1:
    fig_level = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = level,
        title = {'text': "Level (cm)"},
        gauge = {'axis': {'range': [0, 100]}, 'bar': {'color': "#00cc96"}}
    ))
    fig_level.update_layout(height=250, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig_level, use_container_width=True)

with col2:
    fig_flow = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = flow,
        title = {'text': "Flow (L/min)"},
        gauge = {'axis': {'range': [0, 500]}, 'bar': {'color': "#636efa"}}
    ))
    fig_flow.update_layout(height=250, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig_flow, use_container_width=True)

with col3:
    st.metric("Gate Status", "90% Open" if st.session_state.system_active else "Closed")
    if blocked:
        st.error("⚠️ BLOCKAGE DETECTED")
    else:
        st.success("✅ Path Clear")

# --- Section 2: Analytics & Correlation ---
st.subheader("Analytics & Obstruction Signatures")
chart_col, override_col = st.columns([3, 1])

with chart_col:
    # Creating historical dummy data for correlation
    hist_data = pd.DataFrame({
        'Level': np.random.normal(50, 5, 100),
        'Flow': np.random.normal(230, 10, 100)
    })
    # Add some outliers representing blockages
    outliers = pd.DataFrame({'Level': [80, 85, 90], 'Flow': [50, 40, 30]})
    hist_data = pd.concat([hist_data, outliers])

    fig_corr = px.scatter(hist_data, x="Level", y="Flow", 
                 trendline="ols", title="Correlation: Level vs. Flow")
    st.plotly_chart(fig_corr, use_container_width=True)

# --- Section 3: Emergency Override ---
with override_col:
    st.info("System Control")
    if st.button("🚨 EMERGENCY OVERRIDE", use_container_width=True, type="primary"):
        st.session_state.system_active = False
        st.warning("Manual Override Initiated. System Halted.")
    
    if st.button("Reset System", use_container_width=True):
        st.session_state.system_active = True
        st.rerun()

# --- Auto-Refresh Logic ---
time.sleep(2)
st.rerun()