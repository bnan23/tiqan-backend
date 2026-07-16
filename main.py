from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from risk_engine import calculate_risk
from ai_explainer import generate_explanation

app = FastAPI(
    title="Tiqan AI",
    description="AI Fraud Detection Assistant",
    version="1.0"
)

# السماح لواجهة Lovable بالاتصال بالـ Backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TransferRequest(BaseModel):
    receiver_name: str
    iban: str
    phone: str
    amount: float
    reason: str
    source: str
    transferred_before: bool


@app.get("/")
def home():
    return JSONResponse(
        content={
            "title": "تيقّن",
            "message": "مرحبًا 👋🏻",
            "description": "أنا تيقّن، مساعدك الذكي للحماية من الاحتيال المالي."
        },
        media_type="application/json; charset=utf-8"
    )


@app.post("/analyze")
def analyze(request: TransferRequest):

    result = calculate_risk(request)

    explanation = generate_explanation(result)

    result["ai_message"] = explanation

    return result