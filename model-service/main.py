from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os

app = FastAPI()

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class RequestModel(BaseModel):
    prompt: str
    model: str = "gpt-4o-mini"

@app.post("/generate")
def generate_text(request: RequestModel):
    response = client.chat.completions.create(
        model=request.model,
        messages=[
            {"role": "user", "content": request.prompt}
        ]
    )

    output_text = response.choices[0].message.content

    prompt_chars = len(request.prompt)
    response_chars = len(output_text)

    estimated_input_tokens = prompt_chars // 4
    estimated_output_tokens = response_chars // 4
    estimated_total_tokens = estimated_input_tokens + estimated_output_tokens

    estimated_cost = round(estimated_total_tokens * 0.000001, 6)

    return {
        "response": output_text,
        "model": request.model,
        "monitoring": {
            "prompt_characters": prompt_chars,
            "response_characters": response_chars,
            "estimated_input_tokens": estimated_input_tokens,
            "estimated_output_tokens": estimated_output_tokens,
            "estimated_total_tokens": estimated_total_tokens,
            "estimated_cost_usd": estimated_cost
        }
    }