import streamlit as st

def show_route():
    with open("tasks/html/map_route.html", "r", encoding="utf-8") as f:
        html = f.read()
    st.components.v1.html(html, height=650)
