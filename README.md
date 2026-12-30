# AI Research and Report Generator

An AI-powered research automation application that collects information from the web, summarizes research findings, and generates professional research reports in PDF and DOCX formats.

## Features

- **Automated Web Research:** Uses Tavily to search for relevant information.
- **AI Summarization:** Uses Google Gemini to analyze and summarize research findings.
- **Report Generation:** Generates structured research reports with clear sections.
- **Multi-Agent Architecture:** Uses LangGraph to coordinate research, summarization, and writing agents.
- **PDF Export:** Creates downloadable PDF reports.
- **DOCX Export:** Creates editable Microsoft Word reports.
- **Interactive Web Interface:** Built with Streamlit.

## Technology Stack

- Python
- LangGraph
- LangChain
- Google Gemini API
- Tavily Search API
- Streamlit
- ReportLab
- Python-docx

## Project Structure

```text
AI-Research-Report-Generator/
│
├── agents/
│   ├── research_agent.py
│   ├── summarization_agent.py
│   └── writing_agent.py
│
├── utils/
│   ├── pdf_generator.py
│   └── docx_generator.py
│
├── outputs/
├── app.py
├── workflow.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Research-Report-Generator
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Configure your API keys in a `.env` file:

```env
TAVILY_API_KEY=your_tavily_api_key
GEMINI_API_KEY=your_gemini_api_key
```

## Run the Application

```bash
python -m streamlit run app.py
```

Enter a research topic, click **Generate Report**, and download the resulting PDF or Word document.

## Workflow Architecture

1. User enters a research topic.
2. Research Agent retrieves information using Tavily.
3. Summarization Agent analyzes the collected findings using Gemini.
4. Writing Agent generates a structured report using Gemini.
5. LangGraph coordinates the complete workflow.
6. PDF and DOCX generators create downloadable reports.

## Security

API keys are stored in environment variables and should never be committed to GitHub.

## Project Status

Core workflow, report generation, PDF export, DOCX export, and Streamlit interface have been implemented and tested.