# tasks/search_engine.py
import streamlit as st
import requests
from bs4 import BeautifulSoup

def search_engine():
    st.header("🔎 Custom Google Search Engine")

    query = st.text_input("Enter a name to search", "")

    if st.button("Search") and query:
        with st.spinner("Searching Google..."):
            try:
                # Use Google Search (HTML scraping)
                url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
                headers = {
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
                }
                response = requests.get(url, headers=headers)

                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, "html.parser")
                    results = []

                    # Extract search result links
                    for g in soup.select("a"):
                        link = g.get("href")
                        if link and "http" in link and "google" not in link:
                            results.append(link)

                    if results:
                        st.success(f"✅ Found {len(results)} results for **{query}**")
                        for idx, link in enumerate(results[:15], 1):  # Limit 15
                            st.markdown(f"{idx}. [🔗 {link}]({link})")
                    else:
                        st.warning("No links found.")
                else:
                    st.error("Failed to fetch results. Try again.")

            except Exception as e:
                st.error(f"Error: {e}")
