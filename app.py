"""
PavanTech Customer Support RAG Chatbot.

Streamlit interactive UI featuring:
- Full conversation history with device memory
- Automatic device detection or manual selection
- Live learning/debug sidebar showing retrieved chunks, similarity scores, and metadata
- Zero-hallucination grounded responses with citations
"""

import streamlit as st

from src.detector import SUPPORTED_MODELS
from src.generation import PavanSupportEngine

# Page setup
st.set_page_config(
    page_title="PavanTech Support AI",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded",
)


# Cache the engine resource so ChromaDB and embeddings are loaded once
@st.cache_resource(show_spinner="Loading PavanTech knowledge engine & ChromaDB...")
def get_engine():
    return PavanSupportEngine()


engine = get_engine()

# Initialize session states
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "👋 Hello! Welcome to **PavanTech Customer Support**.\n\n"
                "I can help you troubleshoot hardware, charging, battery, screen, "
                "or software issues, and provide warranty/repair pricing "
                "for your device.\n\n"
                "Which PavanTech device are you using today?"
            ),
            "sources": [],
            "device": None,
        }
    ]

if "current_device" not in st.session_state:
    st.session_state.current_device = None

if "last_retrieved_chunks" not in st.session_state:
    st.session_state.last_retrieved_chunks = []

if "last_retrieved_context" not in st.session_state:
    st.session_state.last_retrieved_context = ""


# ------------------ SIDEBAR (DEBUG & CONTROL) ------------------
with st.sidebar:
    st.title("📱 PavanTech Support")
    st.caption("Grounded Customer Support RAG System")

    st.divider()

    # Active Device Status Indicator
    st.subheader("Active Device")
    if st.session_state.current_device:
        st.success(f"**Identified Model:** {st.session_state.current_device}")
    else:
        st.warning("⚠️ **Device:** Not identified yet (Awaiting user input)")

    # Manual Device Selector / Override
    selected_override = st.selectbox(
        "Manual Device Override:",
        options=["Auto-Detect (Conversation)"] + SUPPORTED_MODELS,
        index=(
            0
            if not st.session_state.current_device
            else (
                SUPPORTED_MODELS.index(st.session_state.current_device) + 1
                if st.session_state.current_device in SUPPORTED_MODELS
                else 0
            )
        ),
    )

    if selected_override != "Auto-Detect (Conversation)":
        if st.session_state.current_device != selected_override:
            st.session_state.current_device = selected_override
            st.rerun()

    col_reset, col_clear = st.columns(2)
    with col_reset:
        if st.button("Reset Device", use_container_width=True):
            st.session_state.current_device = None
            st.rerun()
    with col_clear:
        if st.button("Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.current_device = None
            st.session_state.last_retrieved_chunks = []
            st.session_state.last_retrieved_context = ""
            st.rerun()

    st.divider()

    # Learning & Debug Inspector
    st.subheader("🔍 RAG Debug Inspector")
    st.caption("Live view of retrieved vector chunks for senior review")

    if st.session_state.last_retrieved_chunks:
        st.write(f"**Retrieved Chunks:** {len(st.session_state.last_retrieved_chunks)}")
        for i, chunk in enumerate(st.session_state.last_retrieved_chunks, start=1):
            sim_score = chunk.get("similarity", 0.0)
            badge_color = "green" if sim_score > 0.4 else "orange"
            with st.expander(f"Chunk {i}: {chunk.get('title')} ({sim_score:.3f})"):
                st.markdown(f"- **Target Model:** `{chunk.get('model')}`")
                st.markdown(f"- **Similarity Score:** `{sim_score:.4f}`")
                st.markdown(f"- **Source File:** `{chunk.get('source')}`")
    else:
        st.info(
            "No retrieval executed yet. Ask a question to inspect retrieved context."
        )

    st.divider()
    st.markdown("**Architecture Stack:**")
    st.markdown("- Embeddings: `all-MiniLM-L6-v2` (Local)")
    st.markdown("- Vector Database: `ChromaDB` (Persistent)")
    st.markdown("- LLM: `Ollama llama3.1:8b` (Local)")
    st.markdown("- Filter: `model == active_device OR model == 'all'`")


# ------------------ MAIN CHAT DISPLAY ------------------
st.header("PavanTech Support Assistant")
st.write(
    "Ask any question regarding your phone. Our assistant uses metadata-filtered "
    "retrieval to give exact, model-specific answers without guessing."
)

# Render Chat History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("📄 Citations & Sources"):
                for s in msg["sources"]:
                    st.markdown(
                        f"- **{s['title']}** (`{s['source']}`) | Model: *{s['model']}*"
                    )

# Quick Device Selection Buttons (if device is currently unknown)
if not st.session_state.current_device:
    st.markdown("##### Quick Select Your Model:")
    q_cols = st.columns(4)
    for idx, model_name in enumerate(SUPPORTED_MODELS):
        with q_cols[idx]:
            if st.button(
                model_name, key=f"btn_quick_{model_name}", use_container_width=True
            ):
                st.session_state.current_device = model_name
                st.session_state.messages.append(
                    {"role": "user", "content": f"I am using the {model_name}."}
                )
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": (
                            f"Got it! I have set your active device to "
                            f"**{model_name}**. How can I help you with your "
                            f"{model_name} today?"
                        ),
                        "sources": [],
                        "device": model_name,
                    }
                )
                st.rerun()

# User Chat Input
user_input = st.chat_input(
    "Type your question or issue here "
    "(e.g. 'My phone won't charge', 'How much is screen repair?')..."
)

if user_input:
    # 1. Display and store User Message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 2. Process with Support Engine
    with st.chat_message("assistant"):
        with st.spinner("Searching documentation and generating grounded response..."):
            result = engine.answer_query(
                query=user_input, current_device=st.session_state.current_device
            )

            # Update active device in session state if newly resolved
            if result.get("device"):
                st.session_state.current_device = result["device"]

            # Update debug inspector data
            st.session_state.last_retrieved_chunks = result.get("sources", [])
            st.session_state.last_retrieved_context = result.get("context", "")

            # Display response
            st.markdown(result["response"])

            # Display sources expander if present
            if result.get("sources"):
                with st.expander("📄 Citations & Sources"):
                    for s in result["sources"]:
                        st.markdown(
                            f"- **{s['title']}** (`{s['source']}`) "
                            f"| Model: *{s['model']}*"
                        )

    # 3. Store Assistant Message in Chat History
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["response"],
            "sources": result.get("sources", []),
            "device": st.session_state.current_device,
        }
    )

    # Rerun to refresh sidebar status
    st.rerun()
