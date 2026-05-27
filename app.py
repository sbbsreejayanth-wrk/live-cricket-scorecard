import streamlit as st
import requests

# Set the title of your app
st.set_page_config(page_title="Cricket Live", layout="wide")

st.title("🏏 Live Cricket Dashboard")
st.write("Connecting to live match data... stay tuned!")

# A simple layout placeholder
col1, col2 = st.columns(2)

with col1:
    st.header("Match Scorecard")
    st.info("No live match data fetched yet.")

with col2:
    st.header("Commentary")
    st.write("Commentary will appear here soon.")
