# Sankranthi Festival Research and Sentiment Analysis

## Project Overview

This project analyzes the cultural, business, and harvesting sentiment surrounding the upcoming Sankranthi/Pongal 2027 festival across five South Indian states:

- Andhra Pradesh
- Telangana
- Tamil Nadu
- Karnataka
- Kerala

The project uses LangChain and Google's Gemini API to automate research, analyze sentiment, consolidate findings, and generate a structured JSON report.

## Objectives

1. Identify important business regions across the five South Indian states.
2. Identify relevant websites and online sources for regional business and festival research.
3. Analyze cultural, business, and agricultural sentiment.
4. Consolidate research and sentiment findings.
5. Generate a structured JSON report.
6. Perform basic source URL accessibility and relevance checks.

## Key Features

- Automated research using LangChain and Gemini.
- Identification of regional business sectors.
- Cultural sentiment analysis.
- Business and consumer sentiment analysis.
- Harvesting and agricultural sentiment analysis.
- Source URL verification.
- Structured JSON report generation.
- Modular Python code organization.
- Environment-variable-based API key management.

## Technologies Used

- Python
- LangChain
- Google Gemini API
- Pydantic
- python-dotenv
- JSON

## Project Structure

```text
Sankranthi_Festival/
│
├── config/
│   ├── settings.py
│   └── gemini.py
│
├── data/
│
├── outputs/
│   ├── sankranthi_report.json
│   └── sankranthi_report_backup.json
│
├── src/
│   ├── prompts.py
│   ├── research.py
│   ├── sentiment.py
│   ├── consolidation.py
│   ├── schemas.py
│   └── source_verification.py
│
├── .env.example
├── .gitignore
├── main.py
├── update_report.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Sankranthi_Festival
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows:

```bash
.venv\Scripts\activate
```

For Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root directory.

Add your own Gemini API key:

```text
GOOGLE_API_KEY=your_actual_api_key
```

Never upload your actual API key to GitHub.

## How to Run

### Run the complete research workflow

```bash
python main.py
```

This executes the research, sentiment analysis, consolidation, and JSON report generation workflow. It requires an available Gemini API quota.

### Update the existing report

```bash
python update_report.py
```

This script uses the previously generated report to perform source URL checks and clean the sentiment-analysis output without making another Gemini API request.

## Output

The final report is saved at:

```text
outputs/sankranthi_report.json
```

The JSON report contains:

- Project details
- Festival information
- Research findings
- Sentiment analysis
- Source verification results

## Limitations

- Gemini-generated findings are AI-generated estimates and should not be treated as independently verified facts.
- Source verification checks URL accessibility and keyword relevance; it does not confirm the accuracy of every research claim.
- Google Trends search interest, where used, does not directly measure purchasing behavior.
- Agricultural market prices and arrivals do not directly represent farmers' personal sentiment.
- Actual festival business activity and agricultural outcomes may differ from projections.

## Conclusion

This project demonstrates how Python, LangChain, and Gemini can be integrated to automate regional research, analyze cultural and business sentiment, and generate structured JSON reports for an upcoming festival.
