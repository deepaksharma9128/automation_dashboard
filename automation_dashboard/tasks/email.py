import streamlit as st
import smtplib
from email.message import EmailMessage

def send():
    st.subheader("📧 Send Email with Python")

    # Input fields
    sender_email = st.text_input("Sender Email (Gmail only)", placeholder="you@gmail.com")
    app_password = st.text_input("App Password (for Gmail)", type="password")
    receiver_email = st.text_input("Receiver Email", placeholder="receiver@example.com")
    subject = st.text_input("Subject", placeholder="Hello from Streamlit!")
    message_body = st.text_area("Message", height=200)

    if st.button("Send Email"):
        if not (sender_email and app_password and receiver_email and subject and message_body):
            st.error("All fields are required!")
        else:
            try:
                msg = EmailMessage()
                msg['Subject'] = subject
                msg['From'] = sender_email
                msg['To'] = receiver_email
                msg.set_content(message_body)

                with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
                    smtp.starttls()
                    smtp.login(sender_email, app_password)
                    smtp.send_message(msg)

                st.success("✅ Email sent successfully!")
            except Exception as e:
                st.error(f"❌ Failed to send email: {e}")
