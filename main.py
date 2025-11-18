from fastapi import FastAPI
from services.interaction_service import check_interaction
from services.dosage_service import get_dosage
from services.alternative_service import suggest_alternative

app = FastAPI(title="AI Drug Safety System")

@app.get("/")
def root():
    return {"message": "AI Drug Safety System is running"}

@app.get("/interaction")
def interaction(drug1: str, drug2: str):
    return check_interaction(drug1, drug2)

@app.get("/dosage")
def dosage(drug: str, age: int, weight: float):
    return get_dosage(drug, age, weight)

@app.get("/alternative")
def alternative(drug: str):
    return suggest_alternative(drug)
