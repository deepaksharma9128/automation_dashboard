from PIL import Image, ImageDraw, ImageFont
import streamlit as st

def create():
    st.subheader("🖼️ Create a Custom Digital Image")

    text = st.text_input("Enter text to include in the image", value="Hello from Deepak!")
    width = st.slider("Image Width", min_value=200, max_value=1000, value=600)
    height = st.slider("Image Height", min_value=200, max_value=1000, value=400)

    if st.button("Generate Image"):
        img = Image.new('RGB', (width, height), color='skyblue')
        draw = ImageDraw.Draw(img)

        try:
            font = ImageFont.truetype("arial.ttf", 30)
        except:
            font = ImageFont.load_default()

        # Get text size using textbbox
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        position = ((width - text_width) // 2, (height - text_height) // 2)
        draw.text(position, text, fill="black", font=font)

        # st.image(img, caption="Generated Image", use_column_width=True)
        st.image(img, caption="Generated Image", use_container_width=True)

