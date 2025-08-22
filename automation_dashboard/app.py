import streamlit as st
# ----------------------------------------------------------------------------------------------------
# import streamlit as st
import streamlit.components.v1 as components

def show_nearby_grocery():
    st.header("🛒 Nearby Grocery Stores")
    components.html(
        open("grocery_map.html", "r", encoding="utf-8").read(),
        height=600,
    )


# grocery part------------------------------------------------------------------------------------------

def record_and_send_video():
    # Load record.html and inject it into Streamlit
    with open("record.html", "r", encoding="utf-8") as f:
        html = f.read()
    st.components.v1.html(html, height=650)


from tasks import (
    whatsapp, email, sms, llama_vs_deepseek,
    google_search, ram_info, call_task,
    web_scraper, image_creator, linkedin,
    js_camera, js_email, js_cameraEmail, js_videoEmail, js_whatsapp, js_sms, js_location, js_googlemap,
    js_map_route, twitter_post, facebook_post,instagram_post,js_gmail,js_live_stream,js_videoPost,  search_engine 
)

# Set default page state
if "task_type" not in st.session_state:
    st.session_state.task_type = "🏠 Home"

st.set_page_config(page_title="Automation Dashboard", layout="wide")
st.title("🤖 All-in-One Automation Dashboard")
st.sidebar.title("🧭 Navigation")

# Sidebar navigation
task_type = st.sidebar.radio(
    "Select Task Type",
    ["🏠 Home", "Python Tasks", "JavaScript Tasks"],
    index=["🏠 Home", "Python Tasks", "JavaScript Tasks"].index(st.session_state.task_type),
    key="task_type"
)

# ----------------------- Python Tasks --------------------------
if task_type == "Python Tasks":
    selected_task = st.sidebar.selectbox("🐍 Python Tasks", [
        "Send WhatsApp",
        "Send Email",
        "Send SMS",
        "Google Search",
        "LLM Comparison",
        "RAM Usage",
        "Make Call",
        "Download Website",
        "Create Digital Image",
        "Send LinkedIn Message",
        "Test LLaMA vs DeepSeek",
         "Post on Twitter (X)" ,
           "Post on Facebook",
           "Post on Instagram",
           "Custom Search Engine",
    ])

    if selected_task == "Send WhatsApp":
        whatsapp.send()
    elif selected_task == "Send Email":
        email.send()
    elif selected_task == "Send SMS":
        sms.send()
    elif selected_task == "Google Search":
        google_search.search()
    elif selected_task in ["LLM Comparison", "Test LLaMA vs DeepSeek"]:
        llama_vs_deepseek.compare()
    elif selected_task == "RAM Usage":
        ram_info.display()
    elif selected_task == "Make Call":
        call_task.call_control()
    elif selected_task == "Download Website":
        web_scraper.scrape()
    elif selected_task == "Create Digital Image":
        image_creator.create()
    elif selected_task == "Send LinkedIn Message":
        linkedin.send()

    elif selected_task == "Post on Twitter (X)":
        twitter_post.post_to_twitter() 

    elif selected_task == "Post on Facebook":
        facebook_post.post_to_facebook()

    elif selected_task == "Post on Instagram":
        instagram_post.post_to_instagram()

    elif selected_task == "Custom Search Engine":
        search_engine.search_engine()
 
# -------------------- JavaScript Tasks -------------------------
elif task_type == "JavaScript Tasks":
    selected_js_task = st.sidebar.selectbox("🌐 JavaScript Tasks", [
        "Take Photo Using JS",
        "Send Email Using JS",
        "Send Captured Photo via Email",
        "Record Video & Send via Email" ,
         "Live Camera Stream",
         "Record Video & Post Automatically",
        "Send WhatsApp Message",
        "Send SMS via Twilio",
        "Show Geo Location",
        "Show Location on Google Maps (Live View)",
        "Show Route from Current Location to Destination" ,
        "Show Nearby Grocery Stores",
        "Fetch Last Email from Gmail (JS OAuth)",
    ])

    if selected_js_task == "Take Photo Using JS":
        js_camera.take_photo()
    elif selected_js_task == "Send Email Using JS":
        js_email.send_email()
    elif selected_js_task == "Send Captured Photo via Email":
        js_cameraEmail.take_and_send_photo()
    elif selected_js_task == "Record Video & Send via Email":
        js_videoEmail.record_and_send_video()   # ✅ CALLING FUNCTION

    elif selected_js_task == "Record Video & Post Automatically":
        js_videoPost.record_and_post_video()

    elif selected_js_task == "Live Camera Stream":
        js_live_stream.show_live_camera()


    elif selected_js_task == "Send WhatsApp Message":
        js_whatsapp.send_whatsapp_message()
    elif selected_js_task == "Send SMS via Twilio":
        js_sms.send_sms_via_twilio()

    elif selected_js_task == "Show Geo Location":
        js_location.show_geo_location()

    elif selected_js_task == "Show Location on Google Maps (Live View)":
        js_googlemap.show_map()

    elif selected_js_task == "Show Route from Current Location to Destination":
        js_map_route.show_route()

    elif selected_js_task == "Show Nearby Grocery Stores":
        show_nearby_grocery()

    elif selected_js_task == "Fetch Last Email from Gmail (JS OAuth)":
        js_gmail.fetch_last_email()

# ------------------------- Home ------------------------------
elif task_type == "🏠 Home":
    st.markdown(
        """
        <div style='text-align:center; padding-top: 50px;'>
            <h1 style='font-size:3em;'>🌍 Welcome to the World of Automation ⚙️</h1>
            <p style='font-size:1.2em;'>Select a task from the left sidebar to get started!</p>
        </div>
        """,
        unsafe_allow_html=True
    )
