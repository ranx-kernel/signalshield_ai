# SIGNALSHIELD AI
### Evidence-First Multi-Agent Financial Intelligence Platform

**Separate meaningful financial signals from market noise.**

SIGNALSHIELD AI is an AI-powered financial intelligence platform that analyses company financial data using four specialized AI agents: Bull, Bear, Neutral, and Judge. It combines Gemini AI with Yahoo Finance data to generate multiple perspectives, identify potential risks, and provide explainable analytical conclusions.

---

## 1. Problem Statement

Financial markets contain large amounts of information, conflicting opinions, and rapidly changing data. Investors and analysts may find it difficult to distinguish meaningful financial signals from noise.

SIGNALSHIELD AI addresses this challenge through a multi-agent approach in which different AI perspectives independently examine financial information before a Judge agent produces a consolidated conclusion.

## 2. Key Features

- **Multi-Agent Analysis:** Four specialized AI perspectives.
- **Financial Data Integration:** Retrieves company financial information using Yahoo Finance.
- **AI-Powered Reasoning:** Uses Google's Gemini AI.
- **Risk Identification:** Highlights potential financial risks and negative indicators.
- **Explainable Conclusions:** Provides structured analytical perspectives.
- **Web Dashboard:** Simple interface for submitting company tickers and viewing results.
- **REST API:** FastAPI backend for financial analysis.

## 3. Four-Agent Architecture

| Agent | Responsibility |
|---|---|
| Bull Agent | Identifies positive financial indicators and growth opportunities. |
| Bear Agent | Examines negative indicators, weaknesses, and potential risks. |
| Neutral Agent | Provides a balanced interpretation of available financial information. |
| Judge Agent | Reviews the perspectives and generates a consolidated conclusion. |

### Analysis Workflow

1. User enters a company name or ticker.
2. Backend retrieves financial information from Yahoo Finance.
3. Gemini AI receives the available financial data.
4. Four specialized agents generate their perspectives.
5. The Judge agent evaluates the perspectives.
6. The dashboard displays the analysis and financial information.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| AI Model | Google Gemini 3.5 Flash Lite |
| AI SDK | Google Gen AI SDK |
| Financial Data | Yahoo Finance (yfinance) |
| Data Processing | Pandas |
| Frontend | HTML, CSS, JavaScript |
| API Server | Uvicorn |
| Configuration | Python dotenv |

## 5. Project Structure

```text
signalshield-ai/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   └── index.html
│
├── docs/
│
├── .gitignore
└── README.md
```

## 6. Installation and Setup

### Prerequisites
- Python 3.10 or later
- Git
- Google Gemini API key

### Step 1: Clone the repository

```bash
git clone https://github.com/ranx-kernel/signalshield_ai.git
cd signalshield_ai
```

### Step 2: Create a virtual environment

```bash
python -m venv backend/venv
```

Activate it on Windows:

```powershell
.\backend\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r backend/requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file inside the `backend` directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never publish your API key or commit your `.env` file.

### Step 5: Start the application

```bash
cd backend
uvicorn main:app --reload
```

Open the application:

**Dashboard:** http://127.0.0.1:8000

**API Documentation:** http://127.0.0.1:8000/docs

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Checks backend health and AI configuration. |
| POST | `/api/analyze` | Performs multi-agent financial analysis. |

### Example API Request

```json
{
  "company": "TCS"
}
```

The analysis endpoint returns structured information including:
- Company and ticker information
- Financial metrics
- Bull, Bear, Neutral, and Judge perspectives
- Data source and retrieval timestamp
- Analysis disclaimer

## 8. Security Practices

- API credentials are stored in environment variables.
- `.env` files are excluded using `.gitignore`.
- Virtual environments and Python cache files are excluded from version control.
- API responses should be treated as analytical information, not verified financial audits.
- API credentials must never be exposed in frontend code or public repositories.

## 9. Limitations

- Financial data availability depends on Yahoo Finance.
- AI-generated interpretations may contain errors.
- Missing financial metrics can limit analysis quality.
- Historical financial performance does not predict future results.
- AI-generated conclusions require independent verification.
- This platform is an experimental financial intelligence tool, not an investment recommendation service.

## 10. Screenshots

### SIGNALSHIELD AI Dashboard
![Dashboard](docs/screenshots/Dashboard.png)

### Multi-Agent Analysis and Judge Verdict
![AI Judging](docs/screenshots/Judging.png)

## 11. Future Enhancements

- Claim-level evidence verification.
- Automated testing and validation.
- Historical analysis comparisons.
- Improved financial risk scoring.
- Additional financial data sources.
- Enhanced accessibility and user experience.

## 12. Disclaimer

SIGNALSHIELD AI is developed for educational, research, and experimental purposes. Its AI-generated analysis is not independently verified financial advice, an investment recommendation, or a guarantee of future market performance.

## 13. Repository

**GitHub:** https://github.com/ranx-kernel/signalshield_ai

---

**Built with Python, FastAPI, Gemini AI, and Yahoo Finance.**

*Turning financial noise into explainable intelligence.*
