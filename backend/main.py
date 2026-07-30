import os
from dotenv import load_dotenv
from openai import OpenAI
from fastapi import FastAPI
from pydantic import BaseModel

# this makes sure that the the ChatRequest is a string before proceeding
app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # dev only: any page can call this backend
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

# this gets the API key from the .env file in a way that doest expose the key in the code
load_dotenv()
print("Key loaded?", os.getenv("OPENROUTER_API_KEY") is not None)
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# this is the /chat function - this is where it all happens i guess
@app.post("/chat")
def chat(request: ChatRequest):
    completion = client.chat.completions.create(
        model="google/gemma-4-26b-a4b-it:free",
        messages=[
            {"role": "user", "content": request.message}
        ]
    )
    reply = completion.choices[0].message.content
    return {"reply": reply}
