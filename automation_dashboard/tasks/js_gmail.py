# tasks/js_gmail.py
import streamlit as st
import streamlit.components.v1 as components

def fetch_last_email():
    st.subheader("📥 Fetch Last Gmail Email (JS OAuth)")

    st.markdown("""
    **Steps:**
    1. Click **Authorize Gmail** to sign in.
    2. Click **Fetch Last Email** to view your most recent inbox message.
    """)
    
    html_code = """
    <!DOCTYPE html>
    <html>
    <head>
        <script src="https://accounts.google.com/gsi/client" async defer></script>
        <script src="https://apis.google.com/js/api.js"></script>
    </head>
    <body>
        <button id="authorize_button">Authorize Gmail</button>
        <button id="signout_button" style="display:none;">Sign Out</button>
        <button id="fetch_button" style="display:none;">Fetch Last Email</button>
        <pre id="content"></pre>

        <script>
        const CLIENT_ID = "756667647693-tpd0rp1kms3turc9v3fq2pb5n9lsm916.apps.googleusercontent.com";
        const API_KEY = "YOUR_GOOGLE_API_KEY_PLACEHOLDER";
        const DISCOVERY_DOC = "https://www.googleapis.com/discovery/v1/apis/gmail/v1/rest";
        const SCOPES = "https://www.googleapis.com/auth/gmail.readonly";

        let tokenClient;
        let gapiInited = false;
        let gisInited = false;

        document.getElementById('authorize_button').onclick = handleAuthClick;
        document.getElementById('signout_button').onclick = handleSignoutClick;
        document.getElementById('fetch_button').onclick = listMessages;

        function gapiLoaded() {
            gapi.load('client', initializeGapiClient);
        }
        window.onload = function(){
            gapiLoaded();
            gisLoaded();
        };

        async function initializeGapiClient() {
            await gapi.client.init({
                apiKey: API_KEY,
                discoveryDocs: [DISCOVERY_DOC],
            });
            gapiInited = true;
        }

        function gisLoaded() {
            tokenClient = google.accounts.oauth2.initTokenClient({
                client_id: CLIENT_ID,
                scope: SCOPES,
                callback: '', 
            });
            gisInited = true;
        }

        function handleAuthClick() {
            tokenClient.callback = (resp) => {
                if (resp.error !== undefined) {
                    throw(resp);
                }
                document.getElementById('signout_button').style.display = 'block';
                document.getElementById('fetch_button').style.display = 'block';
            };

            if (gapi.client.getToken() === null) {
                tokenClient.requestAccessToken({prompt: 'consent'});
            } else {
                tokenClient.requestAccessToken({prompt: ''});
            }
        }

        function handleSignoutClick() {
            const token = gapi.client.getToken();
            if (token !== null) {
                google.accounts.oauth2.revoke(token.access_token);
                gapi.client.setToken('');
                document.getElementById('signout_button').style.display = 'none';
                document.getElementById('fetch_button').style.display = 'none';
            }
        }

        async function listMessages() {
            let response;
            try {
                response = await gapi.client.gmail.users.messages.list({
                    'userId': 'me',
                    'maxResults': 1
                });
            } catch (err) {
                document.getElementById('content').innerText = err.message;
                return;
            }

            const messages = response.result.messages;
            if (!messages || messages.length == 0) {
                document.getElementById('content').innerText = 'No messages found.';
                return;
            }

            const msg = await gapi.client.gmail.users.messages.get({
                'userId': 'me',
                'id': messages[0].id
            });

            document.getElementById('content').innerText = JSON.stringify(msg.result, null, 2);
        }
        </script>
    </body>
    </html>
    """
    
    components.html(html_code, height=700, scrolling=True)
