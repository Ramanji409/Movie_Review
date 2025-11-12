import streamlit as st
from transformers import pipeline

# Load model
reviews = pipeline("sentiment-analysis")

st.title("Movie Review Sentiment Analyzer")

# Input text from user
user_input = st.text_input("Enter review:")

if st.button("Analyze"):
    if user_input.strip():
        result = reviews(user_input)
        label = result[0]['label']
        score = result[0]['score']

        # Convert label to 0/1
        numeric = 1 if label == "POSITIVE" else 0

        st.write("### ✅ Result")
        st.write(f"**Label:** {label} ({numeric})")
        st.write(f"**Score:** {score:.4f}")
        st.write(result)
    else:
        st.warning("Please enter a review!")
