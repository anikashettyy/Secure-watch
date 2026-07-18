import streamlit as st
import pandas as pd

st.title("🛡 SecureWatch NSM Dashboard")

alerts = pd.read_csv("alerts.csv")
protocols = pd.read_csv("analysis_results.csv")

st.header("🚨 Detected Alerts")
st.dataframe(alerts)

st.metric("Total Alerts", len(alerts))

st.header("📊 Protocol Distribution")
st.bar_chart(
    protocols.set_index("Protocol")
)

st.header("📋 Protocol Statistics")
st.dataframe(protocols)