# tasks/twitter_post.py
import streamlit as st

def post_to_twitter():
    st.header("🐦 Post to Twitter (X)")
    tweet = st.text_area("Enter your tweet", max_chars=280)
    if st.button("Post Tweet"):
        # Dummy function (replace with actual Twitter API integration)
        st.success("✅ Your tweet has been posted successfully!")
