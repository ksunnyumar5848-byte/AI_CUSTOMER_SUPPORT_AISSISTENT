import uuid

import streamlit as st

# NOTE: change "chatbot" to the real file name of your last file
# (the one that contains get_chat_response).
from chat import get_chat_response
from memory import clear_history
from modal import create_chat_model

st.set_page_config(page_title="Customer Support Bot", page_icon="💬", layout="centered")

