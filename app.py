import streamlit as st
from chatbot import generate_response
from emotion import detect_emotion
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="MindCare AI",
    page_icon="🧠",
    layout="centered"
)

# ---------------- GLOBAL GRAPH STYLE ----------------
plt.rcParams.update({
    "text.color": "white",
    "axes.labelcolor": "white",
    "xtick.color": "white",
    "ytick.color": "white"
})

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "mood_history" not in st.session_state:
    st.session_state.mood_history = []

# ---------------- SIDEBAR NAVIGATION ----------------
with st.sidebar:
    st.title("🧠 MindCare AI")

    page = st.radio(
        "Navigate",
        ["💬 Chat", "📊 Mood Analytics"]
    )

    st.divider()

    if st.button("Clear Data"):
        st.session_state.messages = []
        st.session_state.mood_history = []

# ==============================
# 💬 CHAT PAGE
# ==============================
if page == "💬 Chat":

    st.title("💬 Mental Health Chat")

    for message in st.session_state.messages:
        if message["role"] == "user":
            st.chat_message("user").write(message["content"])
        else:
            st.chat_message("assistant").write(message["content"])

    user_input = st.chat_input("How are you feeling today?")

    if user_input:
        st.session_state.messages.append(
            {"role": "user", "content": user_input}
        )

        # Emotion Detection
        emotion_results = detect_emotion(user_input)
        top_emotion = emotion_results[0]["label"]

        st.session_state.mood_history.append({
            "time": datetime.now(),
            "emotion": top_emotion
        })

        with st.spinner("Thinking..."):
            response = generate_response(user_input)

        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )

        st.rerun()

# ==============================
# 📊 MOOD ANALYTICS PAGE
# ==============================
elif page == "📊 Mood Analytics":

    st.title("🌿 Your Wellness Tracker")

    if not st.session_state.mood_history:
        st.info("Start chatting to generate your wellness insights 🌸")
    else:
        df = pd.DataFrame(st.session_state.mood_history)

        emotion_score_map = {
            "joy": 2,
            "love": 1,
            "surprise": 1,
            "neutral": 0,
            "fear": -1,
            "sadness": -2,
            "anger": -2
        }

        df["mood_score"] = df["emotion"].map(emotion_score_map)
        df["time"] = pd.to_datetime(df["time"])

        # ---------------- Dominant Emotion ----------------
        dominant_emotion = df["emotion"].value_counts().idxmax()

        st.subheader("✨ Your Dominant Emotion")
        st.markdown(f"### 🌼 {dominant_emotion.capitalize()}")

        # ---------------- Mood Trend (Small White Line) ----------------
        st.subheader("📈 Mood Trend")

        fig, ax = plt.subplots(figsize=(4, 2))

        ax.plot(
            df["time"],
            df["mood_score"],
            marker="o",
            linewidth=1.5,
            color="white"
        )

        ax.set_facecolor("none")
        fig.patch.set_alpha(0)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.set_ylabel("")
        ax.set_xlabel("")
        ax.set_title("", fontsize=9)

        ax.tick_params(axis='x', labelsize=7)
        ax.tick_params(axis='y', labelsize=7)

        plt.tight_layout()
        st.pyplot(fig)

        # ---------------- Emotion Distribution (White Bars) ----------------
        st.subheader("🌸 Emotion Distribution")

        emotion_counts = df["emotion"].value_counts()

        fig2, ax2 = plt.subplots(figsize=(4, 2))

        emotion_counts.plot(
            kind="bar",
            ax=ax2,
            color="white"
        )

        ax2.set_facecolor("none")
        fig2.patch.set_alpha(0)

        ax2.spines["top"].set_visible(False)
        ax2.spines["right"].set_visible(False)

        ax2.set_ylabel("")
        ax2.set_xlabel("")

        ax2.tick_params(axis='x', labelsize=8)
        ax2.tick_params(axis='y', labelsize=8)

        plt.tight_layout()
        st.pyplot(fig2)

        # ---------------- Wellness Insight ----------------
        st.subheader("🧘 Wellness Insight")

        avg_mood = df["mood_score"].mean()

        if avg_mood > 1:
            insight = "You've been feeling mostly positive 🌞 Keep nurturing what makes you happy."
        elif avg_mood > 0:
            insight = "Your mood is generally balanced 🌿 Continue taking small mindful breaks."
        elif avg_mood > -1:
            insight = "You've experienced some emotional dips 🌧 Consider rest and self-care."
        else:
            insight = "You've been feeling low lately 💙 It might help to talk to someone you trust."

        st.info(insight)