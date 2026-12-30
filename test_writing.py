
from agents.writing_agent import generate_report

topic = "Applications of Artificial Intelligence"

summary = """
Artificial Intelligence is used in healthcare,
education, agriculture, and transportation.

Machine learning helps systems recognize patterns
and generate predictions.

AI is a versatile technology that supports
data-driven decision-making across industries.
"""

report = generate_report(topic, summary)

print("\n===== GENERATED RESEARCH REPORT =====\n")
print(report)
