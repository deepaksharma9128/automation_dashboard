import streamlit as st
import psutil

def display():
    st.subheader("💾 RAM Usage Monitor")

    memory = psutil.virtual_memory()

    st.write(f"**Total RAM:** {memory.total / 1e9:.2f} GB")
    st.write(f"**Available RAM:** {memory.available / 1e9:.2f} GB")
    st.write(f"**Used RAM:** {memory.used / 1e9:.2f} GB")
    st.write(f"**RAM Usage:** {memory.percent}%")

    st.progress(memory.percent / 100)
