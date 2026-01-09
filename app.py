import streamlit as st
from langchain_google_genai import GoogleGenerativeAI

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Student Help Chatbot",
    page_icon="🎓",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Full animated background */
body {
    background: linear-gradient(-45deg, #6a11cb, #2575fc, #43cea2, #ff9966);
    background-size: 400% 400%;
    animation: gradientBG 14s ease infinite;
}

@keyframes gradientBG {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Main card container */
.main {
    background: #f8f9ff;
    border-radius: 26px;
    padding: 35px 30px;
    max-width: 820px;
    margin: auto;
    box-shadow: 0 20px 40px rgba(0,0,0,0.12);
}

/* Centered header */
.header {
    text-align: center;
    margin-bottom: 35px;
}

.title {
    font-size: 40px;
    font-weight: 800;
    color: #6a5acd;
}

.subtitle {
    font-size: 17px;
    color: #444;
    margin-top: 6px;
}

/* Chat container */
.chat-box {
    max-width: 720px;
    margin: auto;
}

/* User bubble */
.user-msg {
    background: linear-gradient(135deg, #43cea2, #185a9d);
    color: white;
    padding: 14px 18px;
    border-radius: 18px;
    margin: 12px 0 12px auto;
    max-width: 85%;
    animation: slideRight 0.4s ease;
}

/* Bot bubble */
.bot-msg {
    background: linear-gradient(135deg, #ff9966, #ff5e62);
    color: white;
    padding: 16px 18px;
    border-radius: 18px;
    margin: 12px auto 12px 0;
    max-width: 85%;
    animation: slideLeft 0.4s ease;
}

/* Animations */
@keyframes slideRight {
    from { opacity: 0; transform: translateX(-30px); }
    to { opacity: 1; transform: translateX(0); }
}

@keyframes slideLeft {
    from { opacity: 0; transform: translateX(30px); }
    to { opacity: 1; transform: translateX(0); }
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="header">
    <div class="title">🎓 Student Help Chatbot</div>
    <div class="subtitle">
        Ask anything about studies, exams, projects, coding & motivation 🚀
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------- LLM ----------------
llm = GoogleGenerativeAI(
    api_key="AIzaSyBKvJsU3xy91swln21-X06zFaBcMLteN1o",
    model="gemini-flash-latest"
)

# ---------------- SESSION ----------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- CHAT INPUT ----------------
user_input = st.chat_input("Type your question here ✨")

if user_input:
    prompt = f"""
    You are a friendly student chatbot.
    Help students with studies, exams, projects, coding, and motivation.

    Conversation history:
    {st.session_state.history}

    User question:
    {user_input}

    Answer in a friendly, encouraging, student-like tone.
    """

    response = llm.invoke(prompt)

    st.session_state.history.append({
        "user": user_input,
        "bot": response
    })

# ---------------- CHAT DISPLAY ----------------
st.markdown("<div class='chat-box'>", unsafe_allow_html=True)

for chat in st.session_state.history:
    st.markdown(
        f"<div class='user-msg'><b>USER:</b> {chat['user']}</div>",
        unsafe_allow_html=True
    )
    st.markdown(
        f"<div class='bot-msg'><b>BOT:</b> {chat['bot']}</div>",
        unsafe_allow_html=True
    )

st.markdown("</div>", unsafe_allow_html=True)
