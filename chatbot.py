import streamlit as st
import google.generativeai as genai

#Load API key securely from Streamlit secrets
api_key = st.secrets["GEMINI_API_KEY"]

# Configure API
genai.configure(api_key=api_key)

# Load model
model = genai.GenerativeModel("gemini-3.5-flash")

# Title
st.title("FarmersKonnect AI Assistant")

# User question
user_question = st.text_input("Ask any question")

if user_question:

    response = model.generate_content(
        f"""
        You are an AI assistant for FarmersKonnect.

        Answer the question clearly and in detail.

        Question:
        {user_question}
        """
    )

    st.write(response.text)