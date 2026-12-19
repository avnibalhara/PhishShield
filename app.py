
import streamlit as st
import joblib
import re
import pandas as pd


# PAGE CONFIGURATION

st.set_page_config(
    page_title="PhishShield",
    page_icon="🛡️",
    layout="wide"
)


# LOAD MODEL

@st.cache_resource
def load_model():

    return joblib.load(
        "models/phishshield_model.pkl"
    )


try:

    model = load_model()

except FileNotFoundError:

    st.error("Model not found. Run train_model.py first.")
    st.stop()


# SESSION HISTORY

if "history" not in st.session_state:

    st.session_state.history = []


# TITLE

st.title("🛡️ PhishShield")

st.subheader("AI-Powered Suspicious Message Detector")

st.write(
    "Analyse messages and identify potential spam patterns."
)


# SIDEBAR

st.sidebar.title("PhishShield")

st.sidebar.info(
    "A beginner cybersecurity project "
    "built using Python and Machine Learning."
)


# KEYWORD DETECTION

keywords = [
    "urgent",
    "verify",
    "password",
    "winner",
    "prize",
    "claim",
    "bank",
    "account",
    "click",
    "free",
    "reward",
    "suspended"
]


def find_indicators(message):

    found = []

    for word in keywords:

        pattern = r"\b" + re.escape(word) + r"\b"

        if re.search(pattern, message, re.IGNORECASE):

            found.append(word)

    if re.search(r"https?://|www\.", message, re.IGNORECASE):

        found.append("Contains a URL")

    return found


# MESSAGE INPUT

st.header("Analyse a Message")

message = st.text_area(
    "Enter your message:",
    placeholder="Paste your message here...",
    height=150
)


# ANALYSIS BUTTON

if st.button("Analyse Message", type="primary"):

    if not message.strip():

        st.warning("Please enter a message first.")

    else:

        prediction = model.predict([message])[0]

        probabilities = model.predict_proba([message])[0]

        spam_confidence = probabilities[
            list(model.classes_).index(1)
        ]

        indicators = find_indicators(message)

        st.divider()

        st.header("Analysis Results")

        if prediction == 1:

            st.error("⚠️ Potential Spam / Scam Message")

        else:

            st.success("No Spam Pattern Detected")

        st.metric(
            "Model Spam Confidence",
            f"{spam_confidence * 100:.2f}%"
        )

        st.subheader("Suspicious Indicators")

        if indicators:

            for item in indicators:

                st.write("⚠️", item)

        else:

            st.write("No indicators from our basic keyword list.")

        st.info(
            "This prediction is not a guarantee of safety. "
            "Always independently verify suspicious messages."
        )

        st.session_state.history.append({

            "Message": message,

            "Prediction": (
                "Spam" if prediction == 1
                else "Legitimate"
            ),

            "Spam Confidence": round(
                spam_confidence * 100, 2
            )

        })


# HISTORY

st.divider()

st.header("📊 Analysis History")

if st.session_state.history:

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    if st.button("Clear History"):

        st.session_state.history = []

        st.rerun()

else:

    st.write("No messages analysed yet.")
