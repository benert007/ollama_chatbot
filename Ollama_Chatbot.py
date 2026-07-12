import streamlit as st

try:
    import ollama
except ImportError:
    print("Package not found. Installing...")
    import sys
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "ollama"])
    import ollama

MODEL_NAME = "llama3-gradient:8b"

st.set_page_config(
    page_title="Local AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Local AI Chatbot")
st.caption(f"Powered by Ollama ({MODEL_NAME})")

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.header("Settings")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# -----------------------------
# Display Previous Messages
# -----------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# Chat Input
# -----------------------------
prompt = st.chat_input("Ask me anything...")

if prompt:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant response
    with st.chat_message("assistant"):

        response_placeholder = st.empty()

        full_response = ""

        stream = ollama.chat(
            model=MODEL_NAME,
            messages=st.session_state.messages,
            stream=True,
        )

        for chunk in stream:
            token = chunk["message"]["content"]
            full_response += token
            response_placeholder.markdown(full_response + "▌")

        response_placeholder.markdown(full_response)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": full_response
        }
    )
