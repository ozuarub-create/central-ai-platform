from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# This will store prompts in memory (simple version)
prompts = {}

class Prompt(BaseModel):
    name: str
    content: str

@app.post("/prompts")
def create_prompt(prompt: Prompt):
    prompts[prompt.name] = prompt.content
    return {"message": "Prompt saved successfully"}

@app.get("/prompts/{name}")
def get_prompt(name: str):
    if name in prompts:
        return {"name": name, "content": prompts[name]}
    return {"error": "Prompt not found"}