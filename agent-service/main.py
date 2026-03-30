from fastapi import FastAPI
import requests

app = FastAPI()

PROMPT_SERVICE_URL = "http://127.0.0.1:8001"
MODEL_SERVICE_URL = "http://127.0.0.1:8002"

@app.get("/run-agent/{prompt_name}")
def run_agent(prompt_name: str):
    # Step 1: get prompt from prompt service
    prompt_response = requests.get(f"{PROMPT_SERVICE_URL}/prompts/{prompt_name}")
    prompt_data = prompt_response.json()

    if "error" in prompt_data:
        return {"error": "Prompt not found"}

    prompt_text = prompt_data["content"]

    # Step 2: send to model service
    model_response = requests.post(
        f"{MODEL_SERVICE_URL}/generate",
        json={"prompt": prompt_text}
    )

    return model_response.json()