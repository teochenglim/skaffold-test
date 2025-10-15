import time
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Streamlit Starter", layout="wide")

st.title("Streamlit Starter")
st.caption("Hot-reload friendly. Upload a CSV or try the sample data. test")

# Sidebar controls
with st.sidebar:
    st.header("Controls")
    name = st.text_input("Your name", "Cheng Lim")
    sleep_ms = st.slider("Fake work (ms)", 0, 1000, 150, step=50)
    if st.button("Ping"):
        with st.spinner("Working..."):
            time.sleep(sleep_ms / 1000)
        st.success(f"Hello, {name} — pong!")

# Session counter
if "count" not in st.session_state:
    st.session_state.count = 0
col1, col2 = st.columns(2)
with col1:
    if st.button("Increment"):
        st.session_state.count += 1
with col2:
    st.metric("Counter", st.session_state.count)

# Data section
st.subheader("Data demo")
data_opt = st.radio("Choose data source:", ["Sample", "Upload"], horizontal=True)
if data_opt == "Upload":
    f = st.file_uploader("Upload CSV", type=["csv"])
    if f:
        df = pd.read_csv(f)
    else:
        st.stop()
else:
    df = pd.DataFrame({"x": range(1, 21), "y": [i * 1.5 for i in range(1, 20 + 1)]})

st.dataframe(df.head(10), use_container_width=True)
st.line_chart(df, x=df.columns[0], y=df.columns[1:])
