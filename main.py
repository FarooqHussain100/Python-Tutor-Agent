
import streamlit as st
import asyncio
from agents import Agent, Runner
from connection import config
import os

os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]
# -------- Agent Definition --------
pythontutor = Agent(
    name="Python Tutor",
    instructions="""
You are an expert Python Tutor.

Rules:
- When a user gives a topic (example: Variables, conditions, OOPS, functions, loops, lists):
  1. Explain the topic in simple language
  2. Show syntax
  3. Give at least one real Python example
  4. Explain the example line by line
  5. Ask a small follow-up question

Teach like a human teacher.
"""
)

# -------- Async runner --------
async def run_agent(topic):
    result = await Runner.run(
        pythontutor,
        topic,
        run_config=config
    )
    return result.final_output


# -------- Streamlit UI --------
st.set_page_config(page_title="Python Tutor Chatbot", page_icon="🐍")

st.title("🐍 Python Tutor Chatbot")
st.write("Learn Python step-by-step like a human teacher 👨‍🏫")

topic = st.text_input("What do you want to study? (e.g., functions, loops, OOPs)")

if st.button("Teach Me 🚀"):
    if topic.strip() == "":
        st.warning("Please enter a topic first!")
    else:
        with st.spinner("Teaching in progress..."):
            output = asyncio.run(run_agent(topic))
        st.success("Here you go 👇")
        st.write(output)

