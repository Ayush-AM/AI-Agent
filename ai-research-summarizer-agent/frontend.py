from database import save_message, load_messages, get_all_messages
import streamlit as st
import time
import uuid
from backend import stream_ai_response

st.set_page_config(page_title="AI Research Summarizer", layout="wide", page_icon="🔬")
st.title("🔬 AI Research Paper Summarizer Agent")
st.caption("Paste a research paper or topic — get summary, key findings, Q&A & study notes")

# ================= SIDEBAR =================
with st.sidebar:
    st.header("📑 Research Sessions")

    if "chats" not in st.session_state:
        st.session_state.chats = {}

    if "current_chat" not in st.session_state:
        new_id = str(uuid.uuid4())
        st.session_state.current_chat = new_id
        st.session_state.chats[new_id] = []

    if st.button("➕ New Paper", use_container_width=True):
        new_id = str(uuid.uuid4())
        st.session_state.current_chat = new_id
        st.session_state.chats[new_id] = []
        st.rerun()

    st.divider()

    for chat_id in st.session_state.chats.keys():
        label = f"📑 {chat_id[:8]}"
        if st.button(label, key=chat_id, use_container_width=True):
            st.session_state.current_chat = chat_id
            st.rerun()

    st.divider()
    st.markdown("### 💡 How to Use")
    st.markdown("""
    **Option 1: Paste Paper Text**  
    Copy-paste the full paper or abstract
    
    **Option 2: Enter a Topic**  
    *"Summarize recent research on Transformers in NLP"*
    
    **Follow-up Questions:**
    - *"Explain the methodology in simpler terms"*
    - *"Create flashcards from this paper"*
    - *"Compare this with attention mechanisms"*
    - *"What are the practical applications?"*
    """)

    st.divider()
    st.markdown("### 📋 What You Get")
    st.markdown("""
    📄 **Concise Summary**  
    🔬 **Key Findings**  
    📊 **Methodology Breakdown**  
    💡 **Critical Analysis**  
    ❓ **Q&A Pairs**  
    📝 **Study Notes**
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
user_input = st.chat_input("Paste a paper, abstract, or enter a research topic...")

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
st.subheader("📊 Research History")

if st.button("Show All Summaries"):
    data = get_all_messages()
    import pandas as pd
    df = pd.DataFrame(data, columns=["ID", "Thread ID", "Role", "Message", "Timestamp"])
    st.dataframe(df, use_container_width=True)
