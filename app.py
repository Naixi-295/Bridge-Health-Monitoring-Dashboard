import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import time

st.set_page_config(page_title="Bridge Health Monitor", layout="wide")

# ----------- THEME -----------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #1f1c2c, #928dab);
    color: white;
}
h1, h2, h3 { text-align:center; color:#00FFD1; }
</style>
""", unsafe_allow_html=True)

st.title("🌉 Bridge Health Monitoring Dashboard")

# ----------- SIMULATED SENSOR DATA -----------
time_series = np.arange(0, 50)

strain = np.random.normal(50, 10, 50)
vibration = np.random.normal(5, 1, 50)
temperature = np.random.normal(30, 5, 50)

# ----------- RISK LOGIC -----------
risk_score = (np.mean(strain)/100) + (np.mean(vibration)/10)

if risk_score < 1:
    status = "✅ SAFE"
    color = "green"
elif risk_score < 1.5:
    status = "⚠️ WARNING"
    color = "orange"
else:
    status = "❌ DANGER"
    color = "red"

# ----------- LAYOUT -----------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Strain")
    fig, ax = plt.subplots()
    ax.plot(time_series, strain)
    ax.grid()
    st.pyplot(fig)

    st.subheader("🌡 Temperature")
    fig2, ax2 = plt.subplots()
    ax2.plot(time_series, temperature)
    ax2.grid()
    st.pyplot(fig2)

with col2:
    st.subheader("📊 Vibration")
    fig3, ax3 = plt.subplots()
    ax3.plot(time_series, vibration)
    ax3.grid()
    st.pyplot(fig3)

    st.subheader("🚨 System Status")
    st.markdown(f"<h2 style='color:{color};'>{status}</h2>", unsafe_allow_html=True)

# ----------- METRICS -----------
st.markdown("---")
st.metric("Avg Strain", f"{np.mean(strain):.2f}")
st.metric("Avg Vibration", f"{np.mean(vibration):.2f}")
st.metric("Avg Temperature", f"{np.mean(temperature):.2f}")
