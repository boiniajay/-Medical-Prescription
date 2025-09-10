from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict

class Req(BaseModel):
    age: int
    drugs: List[str]

class Resp(BaseModel):
    interactions: List[str]
    dosage: Dict[str, str]
    alternatives: List[str]
    explanation: str

app = FastAPI()

@app.post("/analyze", response_model=Resp)
def analyze(req: Req):
    # 1. RAG-based retrieval
    interactions = get_interactions(req.drugs)
    # 2. Dosage logic
    dosage = compute_dosage(req.drugs, req.age)
    # 3. Alternative generation via LLM
    alts = suggest_alternatives(req.drugs, req.age)
    # 4. Explanation via LLM or Watson
    explanation = generate_explanation(req.drugs)
    return Resp(
        interactions=interactions,
        dosage=dosage,
        alternatives=alts,
        explanation=explanation
    )
	import streamlit as st
import requests

st.title("Drug Safety & Interaction Assistant")

age = st.number_input("Patient Age", value=30)
drugs = st.text_input("Enter drug names (comma-separated)")

if st.button("Analyze"):
    payload = {"age": age, "drugs": [d.strip() for d in drugs.split(",")]}
    resp = requests.post("http://localhost:8000/analyze", json=payload).json()

    st.subheader("Interactions")
    for item in resp["interactions"]:
        st.write(f"- {item}")

    st.subheader("Dosage Suggestions")
    for drug, dose in resp["dosage"].items():
        st.write(f"{drug}: {dose}")

    st.subheader("Alternative Medications")
    for alt in resp["alternatives"]:
        st.write(f"- {alt}")

    st.subheader("Explanation")
    st.write(resp["explanation"])
    
    
    
	