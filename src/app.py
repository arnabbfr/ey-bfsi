import streamlit as st
import requests
from agents import MasterAgent

st.title("Loan Sanctioning Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is your customer ID?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        master_agent = MasterAgent()
        response = master_agent.process_request(prompt)
        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

# Salary slip upload
with st.sidebar:
    st.header("Salary Slip Upload")
    uploaded_file = st.file_uploader("Upload your salary slip here", type=['pdf', 'png', 'jpg'])
    if uploaded_file is not None:
        # In a real application, you would process this file.
        # For this MVP, we'll just confirm the upload.
        st.success("Salary slip uploaded successfully!")
