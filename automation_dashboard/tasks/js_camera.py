import streamlit as st
import streamlit.components.v1 as components

def take_photo():
    st.subheader("📸 Take Photo Using Webcam (JS)")

    components.html(
        """
        <div style="text-align:center;">
            <video id="video" width="300" height="250" autoplay style="border:2px solid #333;"></video><br>
            <button onclick="takeSnapshot()">Capture Photo</button><br><br>
            <canvas id="canvas" width="300" height="250" style="display:none;"></canvas>
            <img id="snapshot" style="border:2px solid #333;"/>
        </div>

        <script>
        const video = document.getElementById('video');
        navigator.mediaDevices.getUserMedia({ video: true })
            .then(stream => { video.srcObject = stream; });

        function takeSnapshot() {
            const canvas = document.getElementById('canvas');
            const context = canvas.getContext('2d');
            context.drawImage(video, 0, 0, canvas.width, canvas.height);
            document.getElementById('snapshot').src = canvas.toDataURL('image/png');
            document.getElementById('snapshot').style.display = 'block';
        }
        </script>
        """,
        height=400,
    )
