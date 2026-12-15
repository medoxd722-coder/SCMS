




import re
import joblib
from pathlib import Path
from typing import List, Dict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Smart University Complaint API",
    description="AI-powered University Complaint Classification API",
    version="1.0"
)

# Load the trained model from the same folder
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "baseline_category_model.joblib"

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )

model = joblib.load(MODEL_PATH)

# Store submitted complaints temporarily
complaints: List[Dict] = []


def clean(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


class Complaint(BaseModel):
    text: str


@app.get("/")
def health():
    return {
        "status": "ok",
        "model": "baseline_category_model"
    }


# POST: Submit and classify a complaint
@app.post("/predict")
def predict(complaint: Complaint):

    if not complaint.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Complaint text cannot be empty"
        )

    try:
        cleaned = clean(complaint.text)
        category = model.predict([cleaned])[0]

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )

    new_complaint = {
        "id": len(complaints) + 1,
        "complaint": complaint.text,
        "category": str(category)
    }

    complaints.append(new_complaint)

    return new_complaint


# GET: Retrieve all submitted complaints
@app.get("/complaints")
def get_complaints():
    return {
        "total": len(complaints),
        "complaints": complaints
    }
