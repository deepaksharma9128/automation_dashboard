import streamlit as st

def record_and_send_video():
    st.markdown("## 🎥 Record Video and Send via Email")

    st.warning("Note: Streamlit cannot receive form POST directly. We use EmailJS from frontend instead.")

    st.markdown("""
    <video id="video" width="640" height="480" autoplay muted style="border:1px solid #ccc;"></video>
    <br>
    <button onclick="startRecording()">▶️ Start Recording</button>
    <button onclick="stopRecording()">⏹️ Stop Recording</button>
    <button onclick="sendVideo()">📧 Send via Email</button>

    <script>
    let mediaRecorder;
    let recordedBlobs;

    async function startRecording() {
        recordedBlobs = [];
        const stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: true });
        document.querySelector("#video").srcObject = stream;
        mediaRecorder = new MediaRecorder(stream);
        mediaRecorder.ondataavailable = (e) => {
            if (e.data && e.data.size > 0) {
                recordedBlobs.push(e.data);
            }
        };
        mediaRecorder.start();
        alert("Recording started...");
    }

    function stopRecording() {
        mediaRecorder.stop();
        alert("Recording stopped.");
    }

    async function sendVideo() {
        const blob = new Blob(recordedBlobs, { type: 'video/webm' });
        const file = new File([blob], "recorded_video.webm");

        const formData = new FormData();
        formData.append("file", file);
        formData.append("to_name", "Deepak");
        formData.append("message", "Here is the recorded video.");
        formData.append("from_name", "Automation Dashboard");

        const reader = new FileReader();
        reader.onload = async function() {
            const base64Data = reader.result.split(',')[1];

            emailjs.send("service_cr4ex07", "template_yr2qrb1", {
                to_name: "Deepak",
                from_name: "Automation Dashboard",
                message: "Here is the recorded video.",
                video_base64: base64Data
            }, "RA5IXgQPSvXb6NB5s").then(
                () => alert("Video sent via EmailJS!"),
                (error) => alert("Failed to send: " + error.text)
            );
        };
        reader.readAsDataURL(file);
    }
    </script>

    <script src="https://cdn.jsdelivr.net/npm/emailjs-com@3/dist/email.min.js"></script>
    <script>
        (function(){
            emailjs.init("YOUR_PUBLIC_KEY"); // Replace with your PUBLIC_KEY
        })();
    </script>
    """, unsafe_allow_html=True)
