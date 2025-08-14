import streamlit as st
import requests
import re

# ====== LOGO ======
from PIL import Image
import streamlit as st

# Load and display the logo in the sidebar
logo = Image.open("logo.png")
st.sidebar.image(logo, use_container_width=True)

# ====== STYLING ======
# Load external CSS for consistent styling
with open("style.css", "r") as css_file:
    css = css_file.read()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

# ====== CLEAN RESPONSE ======
# Remove any unwanted HTML tags from API responses
def clean_response(text):
    return re.sub(r'<.*?>', '', text).strip()

# Hugging Face API token from secrets
hf_api_token = st.secrets["huggingface"]["api_token"]

# ====== SESSION STATE ======
# Store messages separately for different modes
if 'messages' not in st.session_state:
    st.session_state['messages'] = []  # General mode chat history
if 'f_messages' not in st.session_state:
    st.session_state['f_messages'] = []  # Focused mode chat history
if 'pending_input' not in st.session_state:
    st.session_state['pending_input'] = None  # Stores last message waiting for API reply

# ====== PAGE TITLE ======
st.title(" DUALIS 🇦🇮 🤖🧠👾")

# ====== MODE SELECTION ======
st.sidebar.title("Mode Selection")
mode = st.sidebar.selectbox("Select the mode", ["General Mode", "Focused Mode"])

# Decide which message history to use depending on selected mode
if mode == "General Mode":
    chat_key = 'messages'
    st.markdown("<h2 class='custom-header'>💬 General Mode</h2>", unsafe_allow_html=True)
else:
    chat_key = 'f_messages'
    st.markdown("<h2 class='custom-header'>🎯 Focused Mode</h2>", unsafe_allow_html=True)

# ====== API CALL ======
# Handles sending user input to the API and returning the model's reply
def get_bot_response(user_input, mode):
    API_URL = "https://router.huggingface.co/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {hf_api_token}",
        "Content-Type": "application/json"
    }

    # Different models for different modes
    if mode == "General Mode":
        payload = {
            "messages": [{"role": "user", "content": user_input}],
            "model": "openai/gpt-oss-120b:cerebras"
        }
    else:
        payload = {
            "messages": [{"role": "user", "content": user_input}],
            "model": "deepseek-ai/DeepSeek-R1-0528:fireworks-ai"
        }

    response = requests.post(API_URL, headers=headers, json=payload)

    # Return clean text if success, otherwise show error
    if response.status_code == 200:
        data = response.json()
        return clean_response(data["choices"][0]["message"]["content"])
    else:
        return f"Error {response.status_code}: {response.text}"

# ====== SHOW CHAT HISTORY ======
for msg in st.session_state[chat_key]:
    if msg['role'] == 'User':
        st.write(f"👤: {msg['content']}")
    else:
        st.write(f"⚙️: {msg['content']}")

# ====== HANDLE PENDING INPUT ======
# If there’s a message waiting for a reply, fetch it now
if st.session_state['pending_input'] is not None:
    bot_reply = get_bot_response(st.session_state['pending_input'], mode)
    st.session_state[chat_key][-1] = {'role': 'Bot', 'content': bot_reply}
    st.session_state['pending_input'] = None
    st.rerun()

# ====== CHAT INPUT FORM ======
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Message", key="user_input", label_visibility="collapsed")
    submit_button = st.form_submit_button("📡")

    if submit_button and user_input.strip():
        # Add user message
        st.session_state[chat_key].append({'role': 'User', 'content': user_input})
        # Temporary placeholder for "typing..." animation
        st.session_state[chat_key].append({'role': 'Bot', 'content': "💭 *Bot is typing...*"})
        st.session_state['pending_input'] = user_input
        st.rerun()

# ====== CLEAR CHAT BUTTON ======
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state[chat_key] = []
    st.session_state['pending_input'] = None
    st.rerun()
