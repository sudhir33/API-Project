from groq import Groq
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(
    page_title="Groq Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Groq Chatbot with Memory")

# Sidebar
st.sidebar.header("Settings")

model = st.sidebar.selectbox(
    "Model",
    [
        "llama-3.1-8b-instant",
        "llama-3.3-70b-versatile"
    ]
)

temperature = st.sidebar.slider(
    "Temperature",
    0.0,
    1.0,
    0.7
)

# Memory initialization
if "mem" not in st.session_state:
    st.session_state.mem = [
        {
            "role": "system",
            "content": """
You are a helpful assistant.
Maximum 3 sentences unless detailed explanation is requested.
"""
        }
    ]

# Clear Chat
if st.sidebar.button("Clear Chat"):
    st.session_state.mem = [st.session_state.mem[0]]
    st.rerun()

# Display chat history
st.subheader("Conversation")

for msg in st.session_state.mem[1:]:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    elif msg["role"] == "assistant":
        st.chat_message("assistant").write(msg["content"])

question = st.chat_input("Ask anything...")

if question:

    st.session_state.mem.append(
        {
            "role": "user",
            "content": question
        }
    )

    messages = st.session_state.mem[0:1] + st.session_state.mem[-10:]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=300
    )

    answer = response.choices[0].message.content

    st.session_state.mem.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.rerun()

# Sidebar statistics
st.sidebar.markdown("---")
st.sidebar.write(
    f"Messages Stored: {len(st.session_state.mem)-1}"
)

st.sidebar.write(
    f"Memory Window: Last 10 messages"
)

# Full memory viewer
with st.sidebar.expander("View Memory"):
    st.json(st.session_state.mem)