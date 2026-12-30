from utils.docx_generator import generate_docx

sample_report = """
# Artificial Intelligence Research Report

## Executive Summary
Artificial Intelligence helps computers perform tasks
that normally require human intelligence.

## Research Findings
AI is used in healthcare, education, agriculture,
and transportation.

## Key Insights
Machine learning helps systems recognize patterns
and make predictions.

## Conclusion
AI supports innovation and data-driven decision-making.
"""

docx_path = generate_docx(sample_report)

print("DOCX generated successfully!")
print("Saved location:", docx_path)