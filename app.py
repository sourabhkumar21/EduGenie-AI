import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

api_key = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="EduGenie AI")

st.title("📚 EduGenie AI")
st.subheader("AI-Powered Study Buddy")

topic = st.text_input("Enter Topic")

task = st.selectbox(
    "Choose Task",
    [
        "Explain Concept",
        "Generate Notes",
        "Generate Quiz",
        "Generate Flashcards"
    ]
)

if st.button("Generate"):

    if task == "Explain Concept":
        st.markdown(f"""
# Understanding {topic}

{topic} is an important concept in computer science and engineering.

## Key Points
- Fundamental concept
- Widely used in industry
- Helps improve problem-solving skills

## Applications
- Software Development
- Artificial Intelligence
- Data Processing
""")

    elif task == "Generate Notes":
        st.markdown(f"""
# Notes on {topic}

## Definition
{topic} is an important academic and technical concept.

## Advantages
- Easy to understand
- Useful in practical applications
- Commonly used in industry

## Summary
{topic} plays a significant role in modern computing and technology.
""")

    elif task == "Generate Quiz":
        st.markdown(f"""
### Quiz on {topic}

1. What is {topic}?

2. Explain the importance of {topic}.

3. Give one real-world application of {topic}.

4. Mention two advantages of {topic}.
""")

    elif task == "Generate Flashcards":
        st.markdown(f"""
### Flashcards

**Q:** What is {topic}?  
**A:** An important academic concept.

**Q:** Why is {topic} important?  
**A:** It has multiple real-world applications.

**Q:** Where is {topic} used?  
**A:** Industry, education, and research.
""")