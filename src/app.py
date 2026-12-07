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
