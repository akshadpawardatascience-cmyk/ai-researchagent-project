import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.topic_agent import generate_topics
from agents.draft_agent import draft_paper
from agents.plagiarism_agent import check_plagiarism
from agents.suggestion_agent import generate_suggestions
from agents.refinement_agent import refine_paper
from agents.citation_agent import generate_references
from agents.formatter_agent import format_paper
from utils.pdf_generator import save_pdf

# STEP 1
topic = input("Enter your research field/topic: ")

# STEP 2
topics = generate_topics(topic)
print("\n📌 Suggested Topics:\n", topics)

# STEP 3
selected_topic = input("\nSelect a topic: ")

# STEP 4
paper = draft_paper(selected_topic)
print("\n📄 Draft Generated\n")

# STEP 5
plagiarism = check_plagiarism(paper)
print(plagiarism)

# STEP 6
suggestions = generate_suggestions(paper)
print(suggestions)

# STEP 7
refined = refine_paper(paper, suggestions)
print("\n✨ Refined Paper Ready\n")

# STEP 8
references = generate_references(selected_topic)

final_paper = refined + "\n" + references

# STEP 9 — FORMAT SELECTION
print("\nChoose Format: IEEE / Springer / IJIRT")
format_type = input("Enter format: ")

formatted_paper = format_paper(final_paper, format_type)

print("\n📄 FORMATTED PAPER:\n")
print(formatted_paper)

# STEP 10 — PDF DOWNLOAD
save = input("\nDo you want to download PDF? (yes/no): ")

if save.lower() == "yes":
    result = save_pdf(formatted_paper)
    print(result)