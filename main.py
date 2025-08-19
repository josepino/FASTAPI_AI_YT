import os
from fastapi import Depends, FastAPI
from pydantic import BaseModel
from dependecies import get_user_identifier
from gemini import Gemini
from dotenv import load_dotenv
from throttling import apply_rate_limit

load_dotenv("gemini_api_data.env")

"""
Basado en https://www.youtube.com/watch?v=uDUfZyNXFX0&list=PL4S4vV59nTUPG_TLmbiGIqs_arDkcq-KC&index=2
"""

app = FastAPI()


def load_system_prompt():
    try: 
        with open("system_prompt.md", "r") as f:
            return f.read()
    except FileNotFoundError:
        return None


system_prompt = load_system_prompt()
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set.")


ai_platform = Gemini(api_key=gemini_api_key, system_prompt=system_prompt)


class ChatRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    response: str

@app.get("/")
async def root():
    return {"message": "API is running"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, user_id: str = 
               Depends(get_user_identifier)):
    apply_rate_limit("user_id")
    response_text = ai_platform.chat(request.prompt)
    return ChatResponse(response=response_text)





    

