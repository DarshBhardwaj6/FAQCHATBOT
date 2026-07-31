import streamlit as st

from chatbot import SmartFAQBot
from utils import load_questions, confidence_percentage

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="SmartFAQ AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD CSS ---------------- #

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- LOAD BOT ---------------- #

@st.cache_resource
def load_bot():
    return SmartFAQBot("faq_data.xlsx")

bot = load_bot()

# ---------------- SESSION STATE ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🤖 SmartFAQ AI")

st.sidebar.markdown("---")

st.sidebar.subheader("📌 Quick Questions")

questions = load_questions("faq_data.xlsx")

selected = st.sidebar.selectbox(
    "Choose a question",
    ["Select..."] + questions
)

if st.sidebar.button("Ask Selected Question"):

    if selected != "Select...":

        answer, score = bot.get_response(selected)

        st.session_state.messages.append(
            ("You", selected)
        )

        st.session_state.messages.append(
            (
                "Bot",
                answer,
                confidence_percentage(score)
            )
        )

st.sidebar.markdown("---")

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.sidebar.markdown("---")

st.sidebar.info(
"""
### About

SmartFAQ AI

✔ NLP Based

✔ TF-IDF Search

✔ Cosine Similarity

✔ Streamlit UI
"""
)

# ---------------- MAIN ---------------- #

st.markdown(
"""
<div class="hero">

<h1>🤖 SmartFAQ AI</h1>

<p>
Your Intelligent Customer Support Assistant
</p>

</div>
""",
unsafe_allow_html=True
)

user_input = st.chat_input("Ask your question...")

if user_input:

    answer, score = bot.get_response(user_input)

    st.session_state.messages.append(
        ("You", user_input)
    )

    st.session_state.messages.append(
        (
            "Bot",
            answer,
            confidence_percentage(score)
        )
    )

# ---------------- CHAT ---------------- #

for message in st.session_state.messages:

    if message[0] == "You":

        with st.chat_message("user"):
            st.markdown(message[1])

    else:

        with st.chat_message("assistant"):

            st.markdown(message[1])

            st.progress(message[2] / 100)

            st.caption(
                f"Confidence : {message[2]}%"
            )

# ---------------- DOWNLOAD ---------------- #

if st.session_state.messages:

    history = ""

    for msg in st.session_state.messages:

        if msg[0] == "You":

            history += f"You : {msg[1]}\n\n"

        else:

            history += f"Bot : {msg[1]}\n\n"

    st.download_button(
        "📥 Download Conversation",
        history,
        file_name="chat_history.txt"
    )

# ---------------- FOOTER ---------------- #

st.markdown(
"""
<hr>

<center>

Built with ❤️ using

Python • Streamlit • Scikit-Learn • NLTK

</center>
""",
unsafe_allow_html=True
)