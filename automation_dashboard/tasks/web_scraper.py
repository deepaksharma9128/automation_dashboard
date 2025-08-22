import streamlit as st
import requests

def scrape():
    st.subheader("🌐 Website Data Downloader")

    url = st.text_input("Enter website URL (e.g. https://example.com)", "https://example.com")

    if st.button("Fetch Website"):
        try:
            response = requests.get(url)
            response.raise_for_status()
            content = response.text

            st.success("Website content fetched successfully ✅")

            st.subheader("🔎 Preview (first 1000 characters)")
            st.code(content[:1000])

            st.download_button(
                label="💾 Download Full HTML",
                data=content,
                file_name="website_data.html",
                mime="text/html"
            )
        except requests.exceptions.MissingSchema:
            st.error("❌ Please enter a valid URL (include http/https)")
        except requests.exceptions.RequestException as e:
            st.error(f"❌ Error fetching website:\n{e}")
