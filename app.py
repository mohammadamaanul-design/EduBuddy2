import streamlit as st

# Custom CSS for dark black and blue theme
dark_blue_css = """
<style>
    body {
        background-color: #0d1117;
        color: #c9d1d9;
    }
    .css-1d391kg {
        background-color: #161b22;
    }
    .streamlit-expanderHeader {
        font-weight: bold;
        color: #58a6ff;
    }
    /* Sidebar styling */
    .css-1d391kg [data-testid="stSidebar"] {
        background-color: #010409;
        color: #58a6ff;
    }
    /* For wide layout */
    .css-18e3th9 {
        background-color: #0d1117;
        color: #c9d1d9;
    }
    /* Chat container */
    .chat-container {
        border-radius: 10px;
        background-color: #161b22;
        padding: 15px;
        min-height: 300px;
        max-height: 500px;
        overflow-y: auto;
    }
    .user-message {
        color: #58a6ff;
        margin-bottom: 0.5rem;
        font-weight: 600;
    }
    .bot-message {
        color: #79c0ff;
        margin-bottom: 0.5rem;
    }
</style>
"""

# Set page config and apply theme CSS
st.set_page_config(page_title="Study AI Chatbot Dashboard", layout="wide")
st.markdown(dark_blue_css, unsafe_allow_html=True)

# Layout setup: left sidebar, main, right sidebar
with st.sidebar:
    st.header("Menu")
    st.write("📅 Daily Planner")
    st.write("🗓️ Weekly Planner")
    st.write("📆 Monthly Planner")
    st.write("🔄 Revision Planner")
    st.write("💡 Flashcards")
    st.write("👥 Study Groups")
    st.write("📈 Progress Graphs")
    st.write("⏳ Days Left for Exams")
    st.write("😊 Mood Analyzer")

# Right sidebar for dark mode toggle (dummy placeholder)
with st.sidebar:
    st.markdown("---")
    dark_mode = st.checkbox("Toggle Dark Mode", value=True, help="Currently enabled (dummy toggle)")

# Main chatbot area centered
st.title("🤖 AI Study Chatbot")

# Chatbot interface
input_text = st.text_input("Say something to your AI Study Assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if input_text:
    st.session_state.chat_history.append({"user": input_text})
    # Placeholder bot response: echo user input reversed
    bot_response = "You said: " + input_text[::-1]
    st.session_state.chat_history.append({"bot": bot_response})

# Show chat history
st.markdown('<div class="chat-container">', unsafe_allow_html=True)
for msg in st.session_state.chat_history:
    if "user" in msg:
        st.markdown(f'<div class="user-message"><b>You:</b> {msg["user"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-message"><b>Bot:</b> {msg["bot"]}</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
# EduBuddy2
