import streamlit as st
import os

# Import our backend logic
from rag_engine import build_vector_store
from agent_backend import get_agent_graph

# --- Page Config ---
st.set_page_config(page_title="Agentic Research Assistant", layout="wide")

st.title("🤖 Agentic Research Assistant")
st.markdown("I can answer questions from your PDF *or* search the web if I need more info.")

# --- Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# CHANGED: We now track the filename instead of just a boolean "True/False"
if "last_processed_file" not in st.session_state:
    st.session_state.last_processed_file = None

if "agent_app" not in st.session_state:
    st.session_state.agent_app = None

# --- Sidebar: File Upload ---
with st.sidebar:
    st.header("1. Upload Knowledge")
    uploaded_file = st.file_uploader("Upload a PDF", type="pdf")
    
    # LOGIC FIX: Check if a file is uploaded AND if it's different from the last one we processed
    if uploaded_file is not None and uploaded_file.name != st.session_state.last_processed_file:
        
        with st.spinner(f"Processing new file: {uploaded_file.name}..."):
            # Save the uploaded file temporarily
            temp_path = "temp_uploaded.pdf"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
                
            # Build the "Memory" (RAG) - this now APPENDS to the persistent DB
            retriever = build_vector_store(temp_path)
            
            # Update the Agent with the new retriever
            st.session_state.agent_app = get_agent_graph(retriever)
            
            # MARK AS PROCESSED: Update the state so we don't re-process immediately
            st.session_state.last_processed_file = uploaded_file.name
            
            st.success(f"✅ Added '{uploaded_file.name}' to Knowledge Base!")
            
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# --- Chat Interface ---

# 1. Display existing chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 2. Handle User Input
if prompt := st.chat_input("Ask a question..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    if st.session_state.agent_app:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                inputs = {"messages": [("user", prompt)]}
                result = st.session_state.agent_app.invoke(inputs)
                response_text = result['messages'][-1].content
                st.markdown(response_text)
                
        st.session_state.messages.append({"role": "assistant", "content": response_text})
    else:
        st.error("⚠️ Please upload a PDF first to initialize the Agent!")