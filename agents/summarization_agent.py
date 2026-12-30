
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()


def summarize_research(research_results):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing!")

    client = genai.Client(api_key=api_key)

    research_text = ""

    for item in research_results:
        research_text += f"""
        Title: {item.get('title', '')}
        Content: {item.get('content', '')}
        Source: {item.get('url', '')}
        """

    prompt = f"""
    You are an expert research analyst.

    Analyze and summarize the following research findings.

    Requirements:
    1. Identify the main topic.
    2. Extract important facts.
    3. Identify key insights.
    4. Avoid repeating information.
    5. Do not invent facts.
    6. Keep the summary clear and structured.

    Research Findings:
    {research_text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
