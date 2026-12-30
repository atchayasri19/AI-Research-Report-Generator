
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()


def generate_report(topic, summary):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing!")

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are a professional research report writer.

    Create a detailed and well-structured research report.

    Research Topic: {topic}

    Research Summary:
    {summary}

    Follow this report structure:

    1. Title
    2. Executive Summary
    3. Introduction
    4. Research Findings
    5. Key Insights
    6. Conclusion
    7. References

    Instructions:
    - Use professional language.
    - Organize information with clear headings.
    - Avoid repeating information.
    - Do not invent facts or references.
    - Use only the information provided.
    - Make the report informative and readable.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
