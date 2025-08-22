import streamlit as st
from twilio.rest import Client

def call_control():
    st.subheader("📞 Make, Hang Up & Track Call (Live Status)")

    if "call_sid" not in st.session_state:
        st.session_state.call_sid = None
    if "call_status" not in st.session_state:
        st.session_state.call_status = "Not started"

    account_sid = st.text_input("Twilio Account SID", type="password")
    auth_token = st.text_input("Twilio Auth Token", type="password")
    twilio_number = st.text_input("Your Twilio Phone Number (e.g., +1415XXXXXXX)")
    receiver_number = st.text_input("Recipient's Phone Number (e.g., +91XXXXXXXXXX)")

    message_url = "http://demo.twilio.com/docs/voice.xml"

    client = None
    if account_sid and auth_token:
        client = Client(account_sid, auth_token)

    if st.button("📞 Make Call"):
        if not (twilio_number and receiver_number):
            st.error("Please fill all fields.")
        else:
            try:
                call = client.calls.create(
                    to=receiver_number,
                    from_=twilio_number,
                    url=message_url
                )
                st.session_state.call_sid = call.sid
                st.session_state.call_status = "queued"
                st.success(f"📞 Call initiated! Call SID: {call.sid}")
            except Exception as e:
                st.error(f"❌ Failed to make call: {e}")

    if st.session_state.call_sid:
        if st.button("🔍 Check Call Status"):
            try:
                call = client.calls(st.session_state.call_sid).fetch()
                st.session_state.call_status = call.status
            except Exception as e:
                st.error(f"❌ Error fetching call status: {e}")

        st.info(f"📡 Live Call Status: `{st.session_state.call_status}`")

        if st.button("🔴 Hang Up Call"):
            try:
                call = client.calls(st.session_state.call_sid).update(status="completed")
                st.success("✅ Call ended.")
                st.session_state.call_status = "completed"
                st.session_state.call_sid = None
            except Exception as e:
                st.error(f"❌ Failed to end call: {e}")
