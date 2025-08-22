import streamlit as st
import streamlit.components.v1 as components

def show_live_camera():
    st.header("📷 Live Camera Stream")
    with open("camera_stream.html", "r", encoding="utf-8") as f:
        html = f.read()
    components.html(html, height=600)
