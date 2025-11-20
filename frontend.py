# Step1: Setup Streamlit
import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000/ask"

st.set_page_config(page_title="MEDCARE", layout="wide")
st.title("MEDCARE – AI Mental Health Therapist")

# ADD SIDEBAR
st.sidebar.header("About MEDCARE")
st.sidebar.info("""
MEDCARE is an AI-powered mental health assistant designed to provide empathetic support and guidance.
It leverages advanced language models to simulate conversations with a compassionate mental health professional.    
**Features:**
- **Therapeutic Conversations**: Engage in supportive dialogues addressing emotional and psychological concerns.
                
""")    

# Initialize chat history in session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Step2: User is able to ask question
# Chat input
user_input = st.chat_input("What's on your mind today?")
if user_input:
    # Append user message
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    
    # AI Agent exists here
    response = requests.post(BACKEND_URL, json={"message": user_input})

    st.session_state.chat_history.append({"role": "assistant", "content": f'{response.json()["response"]} WITH TOOL: [{response.json()["tool_called"]}]'})


# Step3: Show response from backend
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])