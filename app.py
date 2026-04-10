import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from agents.topic_agent import generate_topics
from agents.draft_agent import draft_paper
from agents.plagiarism_agent import check_plagiarism
from agents.suggestion_agent import generate_suggestions
from agents.refinement_agent import refine_paper
from agents.citation_agent import generate_references
from agents.formatter_agent import format_paper
from utils.pdf_generator import save_pdf

st.set_page_config(page_title="Rusborn's AI Research Paper Agent", layout="wide")

st.title("🤖 Rusborn's AI Research Paper Generator")

# STEP 1: INPUT
topic = st.text_input("Enter your research topic:")

if st.button("Generate Topics"):
    topics = generate_topics(topic)
    st.text_area("Suggested Topics", topics, height=200)

# STEP 2: SELECT TOPIC
selected_topic = st.text_input("Select your topic:")

# STEP 3: GENERATE PAPER
if st.button("Generate Paper"):
    paper = draft_paper(selected_topic)
    st.text_area("Draft Paper", paper, height=300)

    plagiarism = check_plagiarism(paper)
    st.text_area("Plagiarism Report", plagiarism)

    suggestions = generate_suggestions(paper)
    st.text_area("Suggestions", suggestions)

    refined = refine_paper(paper, suggestions)
    st.text_area("Refined Paper", refined, height=300)

    references = generate_references(selected_topic)

    final_paper = refined + "\n" + references

    # FORMAT
    format_type = st.selectbox("Select Format", ["IEEE", "Springer", "IJIRT"])

    formatted = format_paper(final_paper, format_type)

    st.text_area("Formatted Paper", formatted, height=300)

    # SAVE PDF
    if st.button("Download PDF"):
        save_pdf(formatted)
        with open("research_paper.pdf", "rb") as f:
            st.download_button("Click to Download", f, file_name="research_paper.pdf")