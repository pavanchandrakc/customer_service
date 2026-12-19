"""
PavanTech Customer Support RAG Chatbot (Minimal UI).

Features:
- Clean centered chat interface with streaming responses
- Session-persisted device memory & quick model pills
- Compact sidebar for device override, chat reset, and retrieved chunk inspection
"""

import streamlit as st

from src.detector import SUPPORTED_MODELS
from src.generation import PavanSupportEngine

st.set_page_config(
    page_title="PavanTech Support",
    page_icon="📱",
    layout="centered",
    initial_sidebar_state="collapsed",
)


@st.cache_resource(show_spinner="Loading knowledge base...")
def get_engine():
    return PavanSupportEngine()


def reset_chat():
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! Which PavanTech phone are you using today?",
            "sources": [],
        }
    ]
    st.session_state.current_device = None
    st.session_state.last_sources = []


engine = get_engine()

if "messages" not in st.session_state:
    reset_chat()
if "current_device" not in st.session_state:
    st.session_state.current_device = None
if "last_sources" not in st.session_state:
    st.session_state.last_sources = []

# Minimal Sidebar (Device Override + Debug Sources)
with st.sidebar:
    st.subheader("Settings & Debug")
    options = ["Auto-detect"] + SUPPORTED_MODELS
    idx = (
        SUPPORTED_MODELS.index(st.session_state.current_device) + 1
        if st.session_state.current_device in SUPPORTED_MODELS
        else 0
    )
    choice = st.selectbox("Device", options=options, index=idx)
    if choice == "Auto-detect" and st.session_state.current_device is not None:
        st.session_state.current_device = None
        st.rerun()
    elif choice != "Auto-detect" and st.session_state.current_device != choice:
        st.session_state.current_device = choice
        st.rerun()

    if st.button("New Chat", use_container_width=True):
        reset_chat()
        st.rerun()

    if st.session_state.last_sources:
        st.divider()
        st.caption("Last Retrieved Chunks")
        for i, s in enumerate(st.session_state.last_sources, start=1):
            st.markdown(
                f"**{i}. {s['title']}** (`{s['similarity']:.2f}`)\n"
                f"`{s['model']}` · `{s['source']}`"
            )

# Minimal Header
st.title("PavanTech Support")
device_label = st.session_state.current_device or "Not selected"
st.caption(f"Device: **{device_label}**")

# Chat History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Sources"):
                for s in msg["sources"]:
                    st.markdown(f"- **{s['title']}** (`{s['source']}`)")

# Quick Model Buttons (only when device is unknown)
if not st.session_state.current_device:
    cols = st.columns(4)
    for col, model_name in zip(cols, SUPPORTED_MODELS):
        if col.button(model_name, key=f"pick_{model_name}", use_container_width=True):
            st.session_state.current_device = model_name
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": (
                        f"Device set to **{model_name}**. " "How can I help you today?"
                    ),
                    "sources": [],
                }
            )
            st.rerun()

# Chat Input
user_input = st.chat_input("Ask a question about your phone...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input, "sources": []}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Searching docs..."):
            prep = engine.prepare_query(
                query=user_input,
                current_device=st.session_state.current_device,
                top_k=3,
            )

        if prep["status"] == "needs_device":
            full_response = prep["response"]
            st.markdown(full_response)
            sources = []
        else:
            st.session_state.current_device = prep["device"]
            sources = prep["sources"]
            st.session_state.last_sources = sources
            full_response = st.write_stream(
                engine.stream_grounded_answer(
                    query=user_input,
                    device=prep["device"],
                    context_chunks=prep["chunks"],
                )
            )
            if sources:
                with st.expander("Sources"):
                    for s in sources:
                        st.markdown(f"- **{s['title']}** (`{s['source']}`)")

    st.session_state.messages.append(
        {"role": "assistant", "content": full_response, "sources": sources}
    )
    st.rerun()
