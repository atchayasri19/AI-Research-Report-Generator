
from utils.pdf_generator import generate_pdf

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

pdf_path = generate_pdf(sample_report)

print("PDF generated successfully!")
print("Saved location:", pdf_path)
