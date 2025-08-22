# File: tasks/js_whatsapp.py
import streamlit as st

def send_whatsapp_message():
    st.subheader("📤 Send WhatsApp Message Using JavaScript")
    with open("whatsapp_sender.html", "r") as f:
        html = f.read()
    st.components.v1.html(html, height=400)
