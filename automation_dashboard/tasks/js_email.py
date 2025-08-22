# tasks/js_email.py

import streamlit as st
import streamlit.components.v1 as components

def send_email():
    st.subheader("📧 Send Email using JavaScript (EmailJS)")

    # Input fields
    to_email = st.text_input("Recipient Email")
    subject = st.text_input("Subject")
    message = st.text_area("Message")

    # Your EmailJS credentials
    SERVICE_ID = "service_cr4ex07"
    TEMPLATE_ID = "template_yr2qrb1"
    PUBLIC_KEY = "RA5IXgQPSvXb6NB5s"

    # Button to trigger JS email sending
    if st.button("Send Email"):
        if to_email and message:
            components.html(f"""
                <script type="text/javascript" src="https://cdn.jsdelivr.net/npm/emailjs-com@3/dist/email.min.js"></script>
                <script type="text/javascript">
                    (function() {{
                        emailjs.init("{PUBLIC_KEY}");
                        emailjs.send("{SERVICE_ID}", "{TEMPLATE_ID}", {{
                            to_email: "{to_email}",
                            subject: "{subject}",
                            message: `{message}`
                        }}).then(function(response) {{
                            alert('✅ Email sent successfully!');
                        }}, function(error) {{
                            alert('❌ Email sending failed: ' + JSON.stringify(error));
                        }});
                    }})();
                </script>
            """, height=0)
        else:
            st.warning("Please fill all fields before sending.")
