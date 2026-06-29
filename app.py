import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(
    page_title="AI SQL Chat",
    page_icon="💬",
    layout="wide"
)

# -------------------------
# CHAT UI STYLE CSS
# -------------------------
st.markdown("""
<style>

body {
    background-color: #0e1117;
}

.title {
    text-align:center;
    font-size:38px;
    font-weight:bold;
    color:#00ffcc;
}

.chat-user {
    background-color:#1f2937;
    padding:10px;
    border-radius:10px;
    margin:10px 0;
    color:white;
}

.chat-ai {
    background-color:#111827;
    padding:10px;
    border-radius:10px;
    margin:10px 0;
    color:#00ffcc;
}

.footer {
    text-align:center;
    color:gray;
    margin-top:20px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# TITLE
# -------------------------
st.markdown("<div class='title'>💬 AI SQL Chat Generator</div>", unsafe_allow_html=True)

st.divider()

# -------------------------
# SIDEBAR SETTINGS
# -------------------------
with st.sidebar:
    st.header("⚙️ Settings")

    db = st.selectbox(
        "Database",
        ["MySQL", "PostgreSQL", "SQLite", "SQL Server", "Oracle"]
    )

    level = st.selectbox(
        "Difficulty",
        ["Easy", "Medium", "Hard"]
    )

    st.markdown("---")
    st.write("💡 Example:")
    st.code("Show top 5 employees with highest salary")

# -------------------------
# SESSION CHAT HISTORY
# -------------------------
if "chat" not in st.session_state:
    st.session_state.chat = []

# -------------------------
# USER INPUT
# -------------------------
user_input = st.text_input("Ask your SQL question:")

if st.button("Send 🚀") and user_input:

    prompt = f"""
You are an expert SQL developer.

Database: {db}
Difficulty: {level}

Return:
1. SQL Query
2. Explanation
3. Optimization Tips

User Question:
{user_input}
"""

    response = model.generate_content(prompt)

    st.session_state.chat.append(("user", user_input))
    st.session_state.chat.append(("ai", response.text))

# -------------------------
# DISPLAY CHAT
# -------------------------
for role, msg in st.session_state.chat:

    if role == "user":
        st.markdown(f"<div class='chat-user'>🧑‍💻 {msg}</div>", unsafe_allow_html=True)

    else:
        st.markdown(f"<div class='chat-ai'>🤖 {msg}</div>", unsafe_allow_html=True)

# -------------------------
# CLEAR CHAT
# -------------------------
if st.button("🗑️ Clear Chat"):
    st.session_state.chat = []

# -------------------------
# FOOTER
# -------------------------
st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    padding:18px;
    color:#9ca3af;
    font-size:14px;
">
     Built with <span style="color:#ff4b4b;"></span> using Streamlit + Gemini AI<br>
    <span style="color:#00ffcc; font-weight:600;">
        Developed by Nachiketh Kundapura
    </span>
</div>
""", unsafe_allow_html=True)