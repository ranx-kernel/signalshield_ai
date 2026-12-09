
import os
import json
from pathlib import Path
from datetime import datetime, timezone

import yfinance as yf

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"

# Load API key from backend/.env
load_dotenv(BACKEND_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL = "gemini-3.5-flash-lite"

app = FastAPI(
    title="SIGNALSHIELD AI",
    description="Evidence-first Financial Intelligence Engine",
    version="3.0.0"
)


# ==========================================
# 2. REQUEST MODEL
# ==========================================

class CompanyRequest(BaseModel):
    company: str


# ==========================================
# 3. BACKEND HEALTH CHECK
# ==========================================

@app.get("/api/health")
def health():

    return {
        "status": "Backend Connected Successfully",
        "ai_configured": bool(API_KEY),
        "ai_model": GEMINI_MODEL
    }


# ==========================================
# 4. FINANCIAL DATA COLLECTION
# ==========================================

def get_stock_data(company):

    symbol = company.strip().upper()

    # Default to NSE ticker for Indian stocks
    if "." not in symbol and "-" not in symbol:
        symbol += ".NS"

    ticker = yf.Ticker(symbol)

    try:
        info = ticker.info or {}
    except Exception:
        info = {}

    try:
        history = ticker.history(
            period="1y",
            auto_adjust=True
        )
    except Exception as error:
        raise ValueError(
            f"Yahoo Finance data retrieval failed: {error}"
        )

    if history is None or history.empty:
        raise ValueError(
            f"No historical stock data found for {symbol}."
        )

    latest_price = float(history["Close"].iloc[-1])
    first_price = float(history["Close"].iloc[0])

    yearly_return = None

    if first_price != 0:
        yearly_return = round(
            ((latest_price - first_price) / first_price) * 100,
            2
        )

    return {

        "company_name": info.get(
            "longName",
            company
        ),

        "ticker": symbol,

        "currency": info.get(
            "currency",
            "Unknown"
        ),

        "latest_available_price": round(
            latest_price,
            2
        ),

        "one_year_price_change_percent": yearly_return,

        "one_year_high": round(
            float(history["High"].max()),
            2
        ),

        "one_year_low": round(
            float(history["Low"].min()),
            2
        ),

        "latest_recorded_volume": int(
            history["Volume"].iloc[-1]
        ),

        "market_cap": info.get("marketCap"),

        "trailing_pe": info.get("trailingPE"),

        "profit_margin": info.get("profitMargins"),

        "revenue_growth": info.get("revenueGrowth"),

        "debt_to_equity": info.get("debtToEquity"),

        "price_record_date": str(
            history.index[-1].date()
        ),

        "data_period": "One year of available historical data"
    }


# ==========================================
# 5. GEMINI AI ANALYSIS ENGINE
# ==========================================

def run_ai_analysis(company, financial_data):

    if not API_KEY:
        raise ValueError(
            "Gemini API key not found. Check backend/.env"
        )

    client = genai.Client(
        api_key=API_KEY
    )

    prompt = f"""
You are SIGNALSHIELD AI, an evidence-first financial
intelligence platform.

Analyse the following company information.

COMPANY:
{company}

FINANCIAL DATA:
{json.dumps(financial_data, indent=2)}

Produce four analytical perspectives.

BULL AGENT:
Identify positive financial signals supported by the data.

BEAR AGENT:
Identify risks and warning signs supported by the data.

NEUTRAL AGENT:
Identify missing information, limitations and facts
requiring verification.

JUDGE AGENT:
Compare the arguments and produce a balanced conclusion.

STRICT RULES:

1. Never invent financial figures.
2. Use only the supplied financial information.
3. Distinguish facts from interpretations.
4. Do not guarantee future stock performance.
5. Do not give buy or sell instructions.
6. Mention missing evidence clearly.
7. Historical returns are not future predictions.
8. Do not claim that Yahoo Finance data is independently audited.

Return ONLY valid JSON in this format:

{{
    "bull": {{
        "view": "Positive or Insufficient Evidence",
        "message": "Explanation"
    }},
    "bear": {{
        "view": "Cautious or Insufficient Evidence",
        "message": "Explanation"
    }},
    "neutral": {{
        "view": "Neutral",
        "message": "Explanation"
    }},
    "judge": {{
        "view": "Evidence Required or Balanced or Cautiously Positive",
        "message": "Final conclusion"
    }}
}}
"""

    # Gemini Interactions API
    interaction = client.interactions.create(
        model=GEMINI_MODEL,
        input=prompt,
        store=False
    )

    response_text = interaction.output_text

    if not response_text:
        raise ValueError(
            "Gemini returned an empty response."
        )

    # Convert Gemini output into JSON
    try:
        result = json.loads(response_text)
    except json.JSONDecodeError:
        raise ValueError(
            "Gemini returned an invalid JSON response."
        )

    # Validate all four agents
    required_agents = [
        "bull",
        "bear",
        "neutral",
        "judge"
    ]

    for agent in required_agents:

        if agent not in result:
            raise ValueError(
                f"Missing AI agent: {agent}"
            )

        if not isinstance(result[agent], dict):
            raise ValueError(
                f"Invalid response from {agent} agent."
            )

        if not all(
            key in result[agent]
            for key in ["view", "message"]
        ):
            raise ValueError(
                f"Incomplete response from {agent} agent."
            )

    return result


# ==========================================
# 6. COMPANY ANALYSIS ENDPOINT
# ==========================================

@app.post("/api/analyze")
def analyze_company(request: CompanyRequest):

    company = request.company.strip()

    if not company:
        raise HTTPException(
            status_code=400,
            detail="Please enter a company name."
        )

    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="Gemini API key missing. Check backend/.env"
        )

    try:

        # Step 1: Retrieve financial information
        financial_data = get_stock_data(company)

        # Step 2: Run Gemini intelligence engine
        agents = run_ai_analysis(
            company,
            financial_data
        )

        # Step 3: Return complete intelligence report
        return {

            "company": financial_data["company_name"],

            "ticker": financial_data["ticker"],

            "analysis_type": (
                "Yahoo Finance + Gemini AI Intelligence"
            ),

            "agents": agents,

            "financial_data": financial_data,

            "source": "Yahoo Finance via yfinance",

            "retrieved_at": datetime.now(
                timezone.utc
            ).isoformat(),

            "disclaimer": (
                "AI-generated research based on available "
                "historical financial information. "
                "Not an independently verified financial audit "
                "or investment recommendation."
            )
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        # Print exact error in VS Code terminal
        print(
            "SIGNALSHIELD ERROR:",
            repr(error)
        )

        raise HTTPException(
            status_code=502,
            detail=(
                "Analysis failed. Check Gemini API access, "
                "model availability, API quota and Yahoo Finance. "
                "See backend terminal for the exact error."
            )
        )


# ==========================================
# 7. FRONTEND DASHBOARD
# ==========================================

app.mount(
    "/",
    StaticFiles(
        directory=FRONTEND_DIR,
        html=True
    ),
    name="frontend"
)
