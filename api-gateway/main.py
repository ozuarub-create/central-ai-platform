from fastapi import FastAPI
import requests

app = FastAPI()

PROMPT_SERVICE_URL = "http://127.0.0.1:8001"

@app.get("/")
def root():
    return {"message": "Central AI Platform is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/prompts/{name}")
def get_prompt_from_service(name: str):
    response = requests.get(f"{PROMPT_SERVICE_URL}/prompts/{name}")
    return response.json()