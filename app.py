import json
import streamlit as st

from agents.planner import plan_lesson
from agents.phonics import phonics_lesson
from agents.math_agent import math_lesson
from agents.story_agent import story_lesson
from agents.llm import ask

with open("memory/child_profile.json") as f:
    profile = json.load(f)

child = profile["child_name"]

st.title("🎓 AI Learning Buddy")

st.subheader(f"Hi {child}! Ready to learn?")

# store lesson in session
if "lesson" not in st.session_state:
    st.session_state.lesson = ""

if "question" not in st.session_state:
    st.session_state.question = ""

if st.button("Start Lesson"):

    lesson = plan_lesson()
    st.session_state.lesson = lesson

    if lesson == "phonics":
        content = phonics_lesson(child)

    elif lesson == "math":
        content = math_lesson(child)

    else:
        content = story_lesson(child)

    st.session_state.question = content

st.write(st.session_state.question)

answer = st.text_input("Your answer")

if st.button("Submit Answer"):

    prompt = f"""
    A child named {child} was asked:

    {st.session_state.question}

    The child answered:
    {answer}

    Respond like a kind teacher.
    If correct celebrate.
    If wrong gently guide.
    """

    feedback = ask(prompt)

    st.success(feedback)