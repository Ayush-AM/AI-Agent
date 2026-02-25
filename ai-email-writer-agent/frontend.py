from database import save_message, load_messages, get_all_messages
import streamlit as st
import time
import uuid
from backend import stream_ai_response

st.set_page_config(page_title="AI Email Writer", layout="wide", page_icon="📧")
st.title("📧 AI Email Writer Agent")
st.caption("Tell me who to write to, the purpose & tone — I'll draft the perfect email")

# ================= SIDEBAR =================
with st.sidebar:
    st.header("✉️ Email Drafts")

    if "chats" not in st.session_state:
        st.session_state.chats = {}

    if "current_chat" not in st.session_state:
        new_id = str(uuid.uuid4())
        st.session_state.current_chat = new_id
        st.session_state.chats[new_id] = []

    if st.button("➕ New Email", use_container_width=True):
        new_id = str(uuid.uuid4())
        st.session_state.current_chat = new_id
        st.session_state.chats[new_id] = []
        st.rerun()

    st.divider()

    for chat_id in st.session_state.chats.keys():
        label = f"✉️ {chat_id[:8]}"
        if st.button(label, key=chat_id, use_container_width=True):
            st.session_state.current_chat = chat_id
            st.rerun()

    st.divider()
    st.markdown("### 💡 Tips")
    st.markdown("""
    **Include these details for best results:**
    - 👤 **Who** — recipient & relationship
    - 🎯 **Purpose** — what you need
    - 🎭 **Tone** — formal/casual/friendly
    - 📝 **Key points** to include
    
    **Example prompts:**
    - *"Write a formal email to my professor requesting a deadline extension for my thesis"*
    - *"Draft a follow-up email after a job interview at Google"*
    - *"Make it more casual and friendly"*
    """)

# ================= CURRENT CHAT =================
current_chat_id = st.session_state.current_chat
if current_chat_id not in st.session_state.chats:
    st.session_state.chats[current_chat_id] = []

messages = st.session_state.chats[current_chat_id]

if not messages:
    db_messages = load_messages(current_chat_id)
    for role, content in db_messages:
        messages.append({"role": role, "content": content})

for msg in messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ================= INPUT =================
user_input = st.chat_input("Describe the email you need...")

if user_input:
    messages.append({"role": "user", "content": user_input})
    save_message(current_chat_id, "user", user_input)

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        for token in stream_ai_response(user_input, current_chat_id):
            full_response += token
            message_placeholder.markdown(full_response + "▌")
            time.sleep(0.01)

        message_placeholder.markdown(full_response)

    messages.append({"role": "assistant", "content": full_response})
    save_message(current_chat_id, "assistant", full_response)

st.divider()
st.subheader("📊 Email Draft History")

if st.button("Show All Drafts"):
    data = get_all_messages()
    import pandas as pd
    df = pd.DataFrame(data, columns=["ID", "Thread ID", "Role", "Message", "Timestamp"])
    st.dataframe(df, use_container_width=True)
