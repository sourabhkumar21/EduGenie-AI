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

    prompt = f"""
    Topic: {topic}

    Task: {task}

    Generate student-friendly content.
    """

    try:
        response = model.generate_content(prompt)
        st.write(response.text)

    except Exception:

        if task == "Explain Concept":
            st.write(f"""
# Understanding {topic}

{topic} is an important concept in computer science and engineering.

Key Points:
- Fundamental concept
- Widely used in industry
- Helps improve problem solving skills

Applications:
- Software Development
- Artificial Intelligence
- Data Processing
""")

        elif task == "Generate Notes":
            st.write(f"""
# Notes on {topic}

## Definition
Brief explanation of {topic}

## Advantages
- Easy to understand
- Useful in practical applications

## Summary
{topic} is an important subject for students.
""")

        elif task == "Generate Quiz":
            st.write(f"""
1. What is {topic}?

2. Explain the importance of {topic}.

3. Give one real-world application of {topic}.

4. Mention two advantages of {topic}.
""")

        elif task == "Generate Flashcards":
            st.write(f"""
Flashcard 1
Q: What is {topic}?
A: A key academic concept.

Flashcard 2
Q: Why is {topic} important?
A: It has multiple real-world applications.

Flashcard 3
Q: Where is {topic} used?
A: Industry and education.
""")