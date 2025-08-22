import streamlit as st
from twilio.rest import Client

def send_sms_via_twilio():
    st.subheader("📨 Send SMS Using Twilio API")

    account_sid = st.text_input("🔑 Twilio Account SID", type="password")
    auth_token = st.text_input("🔒 Twilio Auth Token", type="password")
    twilio_number = st.text_input("📞 Twilio Phone Number (with country code)", value="+1234567890")

    to_number = st.text_input("📱 Receiver's Phone Number (with country code)", value="+919876543210")
    message_body = st.text_area("💬 Message", value="Hello from your Streamlit Automation Dashboard!")

    if st.button("📤 Send SMS"):
        try:
            client = Client(account_sid, auth_token)
            message = client.messages.create(
                body=message_body,
                from_=twilio_number,
                to=to_number
            )
            st.success(f"✅ Message sent successfully! SID: {message.sid}")
        except Exception as e:
            st.error(f"❌ Failed to send SMS: {e}")
