import streamlit as st
import random
import time

st.set_page_config(page_title="Incident Prevention Dashboard")

st.title("🛡 Incident Prevention Dashboard")

risk = round(random.random(), 2)
latency = random.randint(50, 350)
error_rate = random.randint(0, 20)

st.metric("Risk", risk)
st.metric("Latency (ms)", latency)
st.metric("Error %", error_rate)

time.sleep(3)
st.rerun()
