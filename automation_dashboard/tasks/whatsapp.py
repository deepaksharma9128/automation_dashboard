
# tasks/whatsapp.py

import streamlit as st
from twilio.rest import Client
import os

def send():
    st.subheader("📲 Send WhatsApp Message via Twilio Sandbox")

    # Get credentials from environment variables
    account_sid = os.getenv("TWILIO_ACCOUNT_SID", "")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN", "")
    
    if not account_sid or not auth_token:
        st.error("⚠️ Twilio credentials are missing! Please set environment variables TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN.")
        return

    twilio_whatsapp_number = "whatsapp:+14155238886"  # Sandbox FROM number
    your_whatsapp_number = "whatsapp:+919128643842"   # Your number that joined the sandbox

    client = Client(account_sid, auth_token)

    message_text = st.text_area("Write your message here:")

    if st.button("Send WhatsApp Message"):
        if message_text.strip() == "":
            st.warning("⚠️ Message text cannot be empty.")
        else:
            try:
                message = client.messages.create(
                    from_=twilio_whatsapp_number,
                    body=message_text,
                    to=your_whatsapp_number
                )
                st.success(f"✅ Message sent! SID: {message.sid}")
            except Exception as e:
                st.error(f"❌ Error: {e}")
