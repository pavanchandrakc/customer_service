"""
PavanTech Customer Support RAG Chatbot.

Minimal, modern chat UI with:
- Clean header bar with active device pill & one-click New Chat
- Quick-select device buttons & suggested starter prompts
- Live token streaming with compact source citations
- Collapsible sidebar for manual device override & RAG chunk inspection
"""

import streamlit as st

from src.detector import SUPPORTED_MODELS
from src.generation import PavanSupportEngine

st.set_page_config(
    page_title="PavanTech Support",
    page_icon="🎧",
    layout="centered",
    initial_sidebar_state="collapsed",
)

CUSTOM_CSS = """
<style>
#MainMenu, footer {visibility: hidden;}
.block-container {
    max-width: 760px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}
.pt-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 0.75rem;
    margin-bottom: 1rem;
    border-bottom: 1px solid rgba(128, 128, 128, 0.2);
}
.pt-title {
    font-size: 1.45rem;
    font-weight: 700;
    margin: 0;
    letter-spacing: -0.02em;
}
.pt-badge {
    display: inline-block;
    padding: 0.22rem 0.65rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
}
.pt-badge-active {
    background: rgba(16, 185, 129, 0.14);
    color: #10b981;
    border: 1px solid rgba(16, 185, 129, 0.35);
}
.pt-badge-idle {
    background: rgba(148, 163, 184, 0.14);
    color: #94a3b8;
    border: 1px solid rgba(148, 163, 184, 0.3);
}
div.stButton > button {
    border-radius: 10px;
    font-size: 0.86rem;
    font-weight: 500;
    transition: all 0.15s ease;
}
</style>
"""

STARTER_PROMPTS = [
    "My phone won't charge",
    "How do I hard reset my phone?",
    "Screen repair cost?",
]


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


def handle_user_message(prompt_text: str, engine: PavanSupportEngine):
    st.session_state.messages.append(
        {"role": "user", "content": prompt_text, "sources": []}
    )
    with st.chat_message("user"):
        st.markdown(prompt_text)

    with st.chat_message("assistant"):
        with st.spinner("Searching docs..."):
            prep = engine.prepare_query(
                query=prompt_text,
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
                    query=prompt_text,
                    device=prep["device"],
                    context_chunks=prep["chunks"],
                )
            )
            if sources:
                with st.expander(f"Sources ({len(sources)})"):
                    for s in sources:
                        sim = int(s["similarity"] * 100)
                        st.markdown(
                            f"- **{s['title']}** · `{s['source']}` ({sim}% match)"
                        )

    st.session_state.messages.append(
        {"role": "assistant", "content": full_response, "sources": sources}
    )
    st.rerun()


st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
engine = get_engine()

if "messages" not in st.session_state:
    reset_chat()
if "current_device" not in st.session_state:
    st.session_state.current_device = None
if "last_sources" not in st.session_state:
    st.session_state.last_sources = []

# Sidebar: Device override & RAG debug inspector
with st.sidebar:
    st.subheader("Debug & Device")
    options = ["Auto-detect"] + SUPPORTED_MODELS
    idx = (
        SUPPORTED_MODELS.index(st.session_state.current_device) + 1
        if st.session_state.current_device in SUPPORTED_MODELS
        else 0
    )
    choice = st.selectbox("Active Device", options=options, index=idx)
    if choice == "Auto-detect" and st.session_state.current_device is not None:
        st.session_state.current_device = None
        st.rerun()
    elif choice != "Auto-detect" and st.session_state.current_device != choice:
        st.session_state.current_device = choice
        st.rerun()

    if st.session_state.last_sources:
        st.divider()
        st.caption("Retrieved Chunks")
        for i, s in enumerate(st.session_state.last_sources, start=1):
            sim = int(s["similarity"] * 100)
            st.markdown(
                f"**{i}. {s['title']}** ({sim}%)\n" f"`{s['model']}` · `{s['source']}`"
            )

# Top Header Bar
col_title, col_reset = st.columns([5, 1])
with col_title:
    device = st.session_state.current_device
    badge_cls = "pt-badge-active" if device else "pt-badge-idle"
    badge_txt = device if device else "No device selected"
    st.markdown(
        f'<div class="pt-header">'
        f'<span class="pt-title">PavanTech Support</span>'
        f'<span class="pt-badge {badge_cls}">{badge_txt}</span>'
        f"</div>",
        unsafe_allow_html=True,
    )
with col_reset:
    if st.button("New chat", use_container_width=True):
        reset_chat()
        st.rerun()

# Chat History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander(f"Sources ({len(msg['sources'])})"):
                for s in msg["sources"]:
                    sim = int(s["similarity"] * 100)
                    st.markdown(f"- **{s['title']}** · `{s['source']}` ({sim}% match)")

# Quick Device Selection (only when device is unknown)
if not st.session_state.current_device:
    st.caption("Select your model:")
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

# Suggested Starter Prompts (shown right after selecting device, before first question)
elif len(st.session_state.messages) <= 2:
    st.caption("Try asking:")
    p_cols = st.columns(len(STARTER_PROMPTS))
    selected_starter = None
    for col, text in zip(p_cols, STARTER_PROMPTS):
        if col.button(text, key=f"starter_{text}", use_container_width=True):
            selected_starter = text
    if selected_starter:
        handle_user_message(selected_starter, engine)

# Chat Input
user_input = st.chat_input("Ask about charging, screen, reset, warranty...")
if user_input:
    handle_user_message(user_input, engine)
