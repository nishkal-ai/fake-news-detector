# --- Import Required Libraries ---
from dotenv import load_dotenv
import os
import openai
import streamlit as st
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# --- Load API Key from .env file ---
load_dotenv()
openai.api_base = "https://api.groq.com/openai/v1"
openai.api_key = os.getenv("GROQ_API_KEY")

# --- App Title & Description ---
st.title("📰 Fake News Generator & Detector")
st.subheader("Powered by Generative AI (Groq Llama 3)")

# --- User Inputs ---
topic = st.text_input("Enter a topic (e.g., politics, health, technology):")
tone = st.selectbox("Select a tone for generated news:",
                    ["Clickbait", "Sarcastic", "Serious", "Satirical"])
mode = st.radio("What would you like to do?",
                ["Generate Only", "Detect Only", "Generate + Detect"])

# --- Function to Generate Fake News ---
def generate_fake_news(topic: str, tone: str) -> str:
    prompt = f"""
    You are a creative news writer. Generate:
    1. A catchy headline
    2. A short article (150-200 words)
    Topic: {topic}
    Tone: {tone}
    Make it engaging but clearly fictional.
    """
    response = openai.ChatCompletion.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.9,
        max_tokens=400
    )
    return response.choices[0].message["content"]

# --- Function to Detect Fake News ---
def detect_fake_news(article: str) -> str:
    prompt = f"""
    Analyze the following article:
    {article}

    Provide:
    1. A verdict: Real, Fake, Biased, or Misleading
    2. A confidence score (0-100)
    3. A short explanation
    """
    response = openai.ChatCompletion.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=300
    )
    return response.choices[0].message["content"]

# --- Function to Generate Word Cloud ---
def generate_wordcloud(text: str):
    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)

# --- Main Logic: Display Outputs Based on Mode ---
if topic and mode:
    with st.spinner("Processing... Please wait"):
        # --- Generate Fake News Only ---
        if mode == "Generate Only":
            article = generate_fake_news(topic, tone)
            st.write("### 📰 Generated Fake News")
            st.success(article)
            st.write("### ☁️ Word Cloud of Fake News")
            generate_wordcloud(article)

        # --- Detect Fake News Only ---
        elif mode == "Detect Only":
            st.write("### 🕵️ Paste or Enter News Text to Detect")
            user_article = st.text_area("Paste the news article here:")
            if user_article:
                result = detect_fake_news(user_article)
                st.write("### 🔍 Detection Result")
                if "Fake" in result:
                    st.error(result)
                elif "Biased" in result or "Misleading" in result:
                    st.warning(result)
                else:
                    st.success(result)

        # --- Generate and Detect Together ---
        elif mode == "Generate + Detect":
            article = generate_fake_news(topic, tone)
            result = detect_fake_news(article)

            col1, col2 = st.columns(2)
            with col1:
                st.write("### 📰 Generated Fake News")
                st.success(article)
                st.write("### ☁️ Word Cloud of Fake News")
                generate_wordcloud(article)
            with col2:
                st.write("### 🔍 Detection Result")
                if "Fake" in result:
                    st.error(result)
                elif "Biased" in result or "Misleading" in result:
                    st.warning(result)
                else:
                    st.success(result)

# --- Educational Section ---
st.markdown("### 📚 How to Spot Fake News")
st.write("""
- ✅ Check the source credibility
- ⚠️ Look for sensational or exaggerated language
- 🔎 Verify with multiple outlets
- 📰 Watch out for clickbait headlines
""")

# --- Disclaimer ---
st.markdown("**Note: This is for educational and entertainment purposes only.**")