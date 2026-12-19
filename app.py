# Simba-ai


import streamlit as st
import time
from datetime import datetime

st.set_page_config(
    page_title="SIMBA AI",
    page_icon="🦁",
    layout="wide"
)

st.title("🦁 SIMBA AI")
st.subheader("Autonomous Momentum Trading")
st.caption("Paper trading only — 0 kr real capital")

if "balance" not in st.session_state:
    st.session_state.balance = 900.0

if "trades" not in st.session_state:
    st.session_state.trades = []

if "scan_count" not in st.session_state:
    st.session_state.scan_count = 0

st.metric("Simulated balance", f"${st.session_state.balance:.2f}")
st.metric("Total scans", st.session_state.scan_count)

st.divider()

st.subheader("Scanner settings")
st.write("Scan interval: 10 seconds")
st.write("Networks: Solana, Base, BNB Chain, Ethereum, Arbitrum")
st.write("Strategy: Early Momentum Confirmation")

@st.fragment(run_every="10s")
def scanner():
    st.session_state.scan_count += 1
    st.write("🟢 SIMBA scanner is running")
    st.write("Last scan:", datetime.now().strftime("%H:%M:%S"))
    st.info(
        "Market-data connection and momentum signals "
        "will be added in the next development step."
    )

scanner()

st.divider()
st.subheader("Paper trade history")

if st.session_state.trades:
    st.dataframe(st.session_state.trades)
else:
    st.write("No simulated trades yet.")

st.warning(
    "This is the initial dashboard. It does not place real orders "
    "or make simulated purchases yet."
)
