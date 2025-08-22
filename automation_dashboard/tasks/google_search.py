import streamlit as st
import requests

def search():
    st.subheader("🔍 Google Search using Custom Search API")

    API_KEY = st.text_input("Google API Key", type="password")
    SEARCH_ENGINE_ID = st.text_input("Google Search Engine ID", type="password")

    query = st.text_input("Enter search query")
    page = st.number_input("Page number", min_value=1, value=1, step=1)

    def google_search(query, start=1):
        url = "https://www.googleapis.com/customsearch/v1"
        params = {
            "key": API_KEY,
            "cx": SEARCH_ENGINE_ID,
            "q": query,
            "start": start
        }
        resp = requests.get(url, params=params)
        resp.raise_for_status()
        return resp.json().get("items", [])

    if st.button("Search") and query and API_KEY and SEARCH_ENGINE_ID:
        results = google_search(query, start=(page - 1) * 10 + 1)
        if not results:
            st.warning("No results returned.")
        else:
            st.markdown("---")
            for i, item in enumerate(results, start=1):
                st.subheader(f"{i}. {item.get('title')}")
                st.write(item.get("snippet"))
                st.write(item.get("link"))
                st.markdown("---")
