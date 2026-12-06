# Autonomous Research Agent

An AI-powered autonomous research system that automates the research process, from topic decomposition and source discovery to evidence extraction, cross-source comparison, report generation, and quality evaluation.

## Project Overview

The Autonomous Research Agent is designed to conduct structured, evidence-based research with minimal manual intervention.

It uses multiple specialized stages to break down a research topic, discover relevant information, analyze evidence, identify agreements and contradictions, and generate a comprehensive research report with source references.

The system integrates Google Gemini, Tavily, Python, and Streamlit to deliver an interactive research experience.

## Key Features

- **Autonomous Research Planning:** Breaks complex research topics into smaller, manageable research tasks.
- **Web Source Discovery:** Uses Tavily to discover relevant online sources.
- **AI-Powered Analysis:** Uses Google Gemini to analyze collected research information.
- **Structured Evidence Extraction:** Organizes research findings into structured claims and supporting evidence.
- **Cross-Source Comparison:** Identifies agreements, disagreements, contradictions, and evidence gaps.
- **Report Generation:** Produces structured research briefs with citations and findings.
- **Quality Evaluation:** Evaluates the research output for completeness, evidence quality, and reliability.
- **Interactive Interface:** Provides a Streamlit-based interface for conducting research.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | Research analysis and reasoning |
| Tavily API | Web search and source discovery |
| Streamlit | Interactive user interface |
| Trafilatura | Webpage content extraction |

## Project Architecture

The system follows a multi-stage research workflow:

1. **Research Planning:** Gemini-assisted planning breaks the topic into research tasks.
2. **Source Discovery:** Tavily searches the web for relevant sources.
3. **Content Extraction:** Collects and processes information from discovered webpages.
4. **Research Analysis:** Gemini analyzes the collected information.
5. **Evidence Extraction:** Converts analysis into structured research findings.
6. **Evidence Comparison:** Compares findings across sources and identifies conflicting information.
7. **Report Generation:** Produces a structured research report.
8. **Quality Evaluation:** Evaluates the final report and highlights research gaps and limitations.

## Project Structure

```text
Autonomous_Research_Agent_Submission/
│
├── Project_Report.pdf
├── Project_Presentation.pptx
├── README.md
│
├── Source_Code/
│   ├── agents/
│   ├── tools/
│   ├── tests/
│   ├── database/
│   ├── app.py
│   ├── main.py
│   ├── config.py
│   ├── requirements.txt
│   └── .env.example
│
└── Submission_Evidence/
    ├── 01_application_home.png
    ├── 02_research_findings.png
    ├── 03_evidence_comparison.png
    └── 04_quality_evaluation.png
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sanjukta2019/Autonomous-Research-Agent.git
cd Autonomous-Research-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file using `.env.example` as a template.

Add your API credentials:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
TAVILY_API_KEY=your_tavily_api_key
```

**Important:** Never upload your actual `.env` file or API keys to GitHub.

## Running the Application

Launch the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your default web browser.

## How to Use

1. Open the Autonomous Research Agent interface.
2. Enter a research topic.
3. Click **Start Autonomous Research**.
4. The system develops a research plan and discovers relevant web sources.
5. Gemini analyzes the collected information.
6. The extraction stage organizes findings into structured evidence.
7. The comparator examines agreements, disagreements, and evidence gaps across sources.
8. The reporter generates the final research brief.
9. The evaluator assesses the quality of the overall research output.

## Expected Output

The system generates a structured research report containing:

- Executive Summary
- Research Findings
- Supporting Evidence
- Cross-Source Comparison
- Agreements and Contradictions
- Recommendations
- Research Gaps
- Evidence Limitations
- Source References and Citations

## Submission Evidence

The `Submission_Evidence/` folder contains screenshots demonstrating the application and its major capabilities:

- Application Home
- Research Findings
- Evidence Comparison
- Quality Evaluation

## Limitations

- Research quality depends on the availability and reliability of online sources.
- Some websites may restrict automated content extraction.
- AI-generated analysis may contain errors and should be verified against original sources.
- Research findings can include conflicting or incomplete evidence.
- API availability and usage limits may affect execution.

## Future Enhancements

- Integration with academic research databases.
- Improved source credibility scoring.
- Advanced citation verification.
- Multi-agent collaboration and task delegation.
- Export reports into PDF and DOCX formats.
- Enhanced research evaluation and benchmarking.

## Author

**Sanjukta Bag**

## Project

**Autonomous Research Agent**

An intelligent research automation system designed to transform complex research questions into structured, evidence-based insights.
