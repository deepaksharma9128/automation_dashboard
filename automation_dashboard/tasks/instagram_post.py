# tasks/instagram_post.py

import streamlit as st

def post_to_instagram():
    st.header("📸 Post on Instagram")

    post_text = st.text_area("Write your Instagram caption here")
    image = st.file_uploader("Upload an image to post", type=["jpg", "jpeg", "png"])

    if st.button("Post to Instagram"):
        if post_text and image:
            st.success("✅ (Mock) Instagram post created successfully!")
            st.info("⚠️ Note: Real posting requires the Instagram Graph API (Business Account only).")
        else:
            st.warning("Please provide both an image and a caption.")
