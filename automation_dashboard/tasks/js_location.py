import streamlit as st

def show_geo_location():
    st.subheader("📍 Show Current Geo Location")

    with open("location.html", "r", encoding="utf-8") as f:
        html = f.read()


    st.components.v1.html(html, height=300)
