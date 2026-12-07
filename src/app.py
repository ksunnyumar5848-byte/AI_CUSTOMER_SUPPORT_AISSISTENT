import uuid

import streamlit as st

# NOTE: change "chatbot" to the real file name of your last file
# (the one that contains get_chat_response).
from chat import get_chat_response
from memory import clear_history
from modal import create_chat_model

st.set_page_config(page_title="Customer Support Bot", page_icon="💬", layout="centered")


# ---------- helpers ----------
@st.cache_resource
def load_model():
    """Create the Gemini chat model once and reuse it."""
    return create_chat_model()


def pick(obj, *names, default=None):
    """Read the first field that exists (your field names have different spellings)."""
    for name in names:
        if hasattr(obj, name):
            return getattr(obj, name)
    return default


def render_meta(meta: dict) -> None:
    """Show intent, confidence and human-support flag under a bot reply."""
    col1, col2, col3 = st.columns(3)
    col1.caption(f"🏷️ Intent: **{meta['intent']}**")
    col2.caption(f"📊 Confidence: **{meta['confidence']:.0%}**")
    if meta["human"]:
        col3.caption("🙋 **Human support needed**")
    else:
        col3.caption("🤖 Bot can handle")


# ---------- session state ----------
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    # each item: {"role": "user"/"assistant", "content": str, "meta": dict | None}
    st.session_state.messages = []

session_id = st.session_state.session_id

# ---------- sidebar ----------
with st.sidebar:
    st.header("⚙️ Chat Controls")
    st.caption(f"Session: `{session_id[:8]}`")
    if st.button("🗑️ Clear chat", use_container_width=True):
        clear_history(session_id)
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.markdown(
        "Ask about **billing, refunds, technical issues** or general questions. "
        "If the bot is unsure, it will suggest human support."
    )

# ---------- main page ----------
st.title("💬 Customer Support Assistant")
st.caption("Powered by Gemini + LangChain")

# Show old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("meta"):
            render_meta(msg["meta"])

# Chat input
user_text = st.chat_input("Type your message here...")

if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text, "meta": None})
    with st.chat_message("user"):
        st.markdown(user_text)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = get_chat_response(session_id, user_text, model=load_model())
            except Exception as error:
                st.error(f"Something went wrong: {error}")
                st.stop()

        reply = pick(result, "response", default="")
        meta = {
            "intent": pick(result, "intent", default="Other"),
            "confidence": float(pick(result, "confidance", "confidence", default=0.0)),
            "human": bool(
                pick(result, "require_Human_support", "requires_human_support", default=False)
            ),
        }

        st.markdown(reply)
        render_meta(meta)

    st.session_state.messages.append({"role": "assistant", "content": reply, "meta": meta})