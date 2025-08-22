import streamlit as st
from twilio.rest import Client

def send():
    st.subheader("📱 Send SMS using Twilio")

    # Input fields
    account_sid = st.text_input("Twilio Account SID", type="password")
    auth_token = st.text_input("Twilio Auth Token", type="password")
    twilio_number = st.text_input("Your Twilio Phone Number (e.g., +1234567890)")
    receiver_number = st.text_input("Recipient's Phone Number (e.g., +919123456789)")
    message_body = st.text_area("Message", height=150)

    if st.button("Send SMS"):
        if not (account_sid and auth_token and twilio_number and receiver_number and message_body):
            st.error("❗ All fields are required.")
        else:
            try:
                client = Client(account_sid, auth_token)
                message = client.messages.create(
                    body=message_body,
                    from_=twilio_number,
                    to=receiver_number
                )
                st.success(f"✅ SMS sent successfully! Message SID: {message.sid}")
            except Exception as e:
                st.error(f"❌ Error sending SMS: {e}")
