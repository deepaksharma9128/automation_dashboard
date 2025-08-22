# tasks/js_camera.py

import streamlit as st
import streamlit.components.v1 as components

def take_and_send_photo():
    st.subheader("📸 Capture & Email Photo (Optimized for EmailJS)")

    # SERVICE_ID = "your_service_id"
    # TEMPLATE_ID = "your_template_id"
    # PUBLIC_KEY = "your_public_key"

    SERVICE_ID = "service_cr4ex07"
    TEMPLATE_ID = "template_yr2qrb1"
    PUBLIC_KEY = "RA5IXgQPSvXb6NB5s"

    to_email = st.text_input("Send Photo To (Email)")
    if st.button("Open Camera & Send"):
        if to_email:
            components.html(f"""
                <script src="https://cdn.jsdelivr.net/npm/emailjs-com@3/dist/email.min.js"></script>
                <video id="video" width="320" height="240" autoplay></video><br>
                <button onclick="captureAndSend()">📸 Capture & Send</button>
                <canvas id="canvas" width="320" height="240" style="display:none;"></canvas>
                <script>
                    navigator.mediaDevices.getUserMedia({{ video: true }})
                        .then(function(stream) {{
                            document.getElementById('video').srcObject = stream;
                        }})
                        .catch(function(error) {{
                            alert("Camera access error: " + error);
                        }});

                    function captureAndSend() {{
                        const canvas = document.getElementById('canvas');
                        const context = canvas.getContext('2d');
                        const video = document.getElementById('video');

                        context.drawImage(video, 0, 0, canvas.width, canvas.height);

                        // Compress image to JPEG with low quality
                        const dataURL = canvas.toDataURL('image/jpeg', 0.4); // 0.4 = 40% quality

                        emailjs.init("{PUBLIC_KEY}");
                        emailjs.send("{SERVICE_ID}", "{TEMPLATE_ID}", {{
                            to_email: "{to_email}",
                            photo_data: dataURL
                        }}).then(function(response) {{
                            alert("✅ Photo sent successfully!");
                        }}, function(error) {{
                            alert("❌ Failed to send photo: " + JSON.stringify(error));
                        }});
                    }}
                </script>
            """, height=600)
        else:
            st.warning("Please enter recipient email.")
