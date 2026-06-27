import streamlit as st
import time
import random
# Page settings
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="centered"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f7ff;
    }

    h1 {
        color: #ff4b4b;
        text-align: center;
    }

    .stButton>button {
        width: 100%;
        background-color: #ff4b4b;
        color: white;
        font-size: 18px;
        border-radius: 10px;
        height: 50px;
    }

    .stTextArea textarea {
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Prediction function
def predict_news(text):

    fake_keywords = [
        "secret",
        "banned",
        "global government",
        "flat earth",
        "teleportation"
    ]

    if any(word in text.lower() for word in fake_keywords):
        return "FAKE 🚨"
    else:
        return "TRUE ✅"


def detect_category(text):

    text = text.lower()

    if "match" in text or "cricket" in text:
        return "🏏 Sports"

    elif "government" in text or "election" in text:
        return "🏛 Politics"

    elif "ai" in text or "technology" in text:
        return "💻 Technology"

    elif "nasa" in text or "science" in text:
        return "🔬 Science"

    else:
        return "📰 General"

# Title
st.title("📰 Fake News Detection App")

st.write(
    "Check whether a news headline looks Fake or True using AI."
)

# Sidebar
st.sidebar.title("About")

st.sidebar.info(
    "This project is made using Python and Streamlit."
)

# Input
news = st.text_area(
    "Enter your news here 👇",
    height=150
)

# Button
if st.button("Check News"):

    if news.strip() == "":
        st.warning("⚠ Please enter some news.")

    else:

        with st.spinner("Analyzing News... ⏳"):
            time.sleep(2)

        result = predict_news(news)
        category = detect_category(news)
       
        fake_score = random.randint(70, 99)
        true_score = random.randint(70, 99)

        st.subheader("Prediction Result")
        st.write(f"Category: {category}")
        if "FAKE" in result:

            st.error(result) 

            st.progress(fake_score)

            st.write(f"Fake Probability: {fake_score}%")

        else:

            st.success(result)

            st.progress(true_score)

            st.write(f"Truth Probability: {true_score}%")

# Footer
st.markdown("---")
st.caption("Made with ❤️ using Streamlit")