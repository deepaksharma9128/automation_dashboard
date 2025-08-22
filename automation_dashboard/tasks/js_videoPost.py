# tasks/js_videoPost.py
import streamlit as st
import streamlit.components.v1 as components

def record_and_post_video():
    st.subheader("📹 Record Video & Post Automatically")
    with open("video_post.html", "r", encoding="utf-8") as f:
        html = f.read()
    components.html(html, height=650)
