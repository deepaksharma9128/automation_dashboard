import streamlit as st
import requests

def send():
    st.subheader("🔗 Send LinkedIn Message")

    access_token = st.text_input("Access Token", type="password")
    recipient_urn = st.text_input("Recipient URN (e.g. urn:li:person:xxxxx)")
    message = st.text_area("Your Message")

    if st.button("📨 Send Message"):
        if not access_token or not recipient_urn or not message:
            st.warning("Please fill all fields.")
            return

        url = "https://api.linkedin.com/v2/messages"

        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }

        payload = {
            "recipients": {
                "values": [
                    {
                        "personUrn": recipient_urn
                    }
                ]
            },
            "subject": "LinkedIn Message",
            "body": message
        }

        try:
            response = requests.post(url, headers=headers, json=payload)
            if response.status_code == 201:
                st.success("✅ Message sent successfully!")
            else:
                st.error(f"❌ Failed: {response.status_code}\n{response.text}")
        except Exception as e:
            st.error(f"❌ Error: {e}")
