# AI Research and Report Generator

An AI-powered research automation application that collects information from the web, summarizes research findings, and generates professional research reports in PDF and DOCX formats.

## Features

- **Automated Web Research:** Uses Tavily to search for relevant information from the web.
- **AI Summarization:** Uses Google Gemini to analyze and summarize research findings.
- **Report Generation:** Generates structured research reports with clear sections.
- **Multi-Agent Architecture:** Uses LangGraph to coordinate research, summarization, and writing agents.
- **PDF Export:** Creates downloadable PDF research reports.
- **DOCX Export:** Creates editable Microsoft Word reports.
- **Interactive Web Interface:** Provides a user-friendly interface built with Streamlit.

## Technology Stack

- Python
- LangGraph
- LangChain
- Google Gemini API
- Tavily Search API
- Streamlit
- ReportLab
- python-docx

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
│
├── app.py
├── workflow.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/atchayasri19/AI-Research-Report-Generator.git
cd AI-Research-Report-Generator
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Keys

Create a `.env` file in the project's root directory and add your API keys:

```env
TAVILY_API_KEY=your_tavily_api_key
GEMINI_API_KEY=your_gemini_api_key
```

**Important:** Never upload your actual `.env` file or API keys to GitHub. The `.env.example` file contains placeholder values only.

## Run the Application

Start the Streamlit application using:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

Enter a research topic, click **Generate Report**, review the generated report, and download it in PDF or DOCX format.

## Workflow Architecture

The application follows a multi-agent workflow:

1. **User Input:** The user enters a research topic.
2. **Research Agent:** Retrieves relevant information using the Tavily Search API.
3. **Summarization Agent:** Analyzes and summarizes the collected research using Google Gemini.
4. **Writing Agent:** Generates a structured research report using Google Gemini.
5. **Workflow Orchestration:** LangGraph coordinates the agents and manages the execution flow.
6. **Report Export:** PDF and DOCX generators create downloadable research documents.

## Security

- API keys are stored in environment variables.
- The `.env` file is excluded from Git tracking.
- The `.env.example` file provides a template for configuring API keys.
- Never share or commit private API credentials.

## Project Status

Core workflow, web research, AI summarization, report generation, PDF export, DOCX export, and the Streamlit interface have been implemented and tested.

## Author

**Atchayasri R**

GitHub: https://github.com/atchayasri19

LinkedIn: https://linkedin.com/in/atchayasri19

## Repository

https://github.com/atchayasri19/AI-Research-Report-Generator