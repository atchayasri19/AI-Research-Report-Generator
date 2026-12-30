
from agents.summarization_agent import summarize_research

sample_research = [
    {
        "title": "Applications of Artificial Intelligence",
        "content": "Artificial Intelligence is used in healthcare, education, agriculture, and transportation. Machine learning helps systems identify patterns and make predictions.",
        "url": "https://example.com/ai-applications"
    }
]

summary = summarize_research(sample_research)

print("\n===== RESEARCH SUMMARY =====\n")
print(summary)
