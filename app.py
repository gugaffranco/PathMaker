import streamlit as st

import pathmaker.config as config


def placeholder_reply(message: str) -> str:
    """TEMPORARY: to replace with the agent (pathmaker/agent.py) when it exists."""
    return "The assistant is not connected yet. You wrote: " + message

DISCLOSURE = ("You are chatting with an AI assistant, not a person. "
              "Its answers can be wrong, so check important details with the companies.")

st.set_page_config(page_title="PathMaker", page_icon="🧭", layout="centered")
st.title("PathMaker")
st.info(DISCLOSURE)

#One single dictionary for everything that has to last between runs, made once per browser tab.
if "chat" not in st.session_state:
    st.session_state.chat = {"shown": []}
chat = st.session_state.chat

for role, text in chat["shown"]:
    with st.chat_message(role):
        st.markdown(text)

if message := st.chat_input("Tell me what you are looking for at the fair", submit_mode="disable"):
    with st.chat_message("user"):
        st.markdown(message)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = placeholder_reply(message)
        st.markdown(reply)
    chat["shown"] += [("user", message), ("assistant", reply)]

with st.sidebar:
    if st.button("Clear conversation"):
        st.session_state.chat = {"shown": []}
        st.rerun()