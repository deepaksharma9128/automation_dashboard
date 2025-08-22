import streamlit as st

def show_map():
    with open("tasks/html/map_location.html", "r", encoding="utf-8") as f:
        html = f.read()
    st.components.v1.html(html, height=600)
