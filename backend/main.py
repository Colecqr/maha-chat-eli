import os
from dotenv import load_dotenv
from openai import OpenAI
from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer 
import psycopg
from pgvector.psycopg import register_vector

# the embedding model for embedding prompts, the same free one used for seeding
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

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
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# this is the /chat function - this is where the RAG happens.
@app.post("/chat")
def chat(request: ChatRequest):

    # embed the users question
    question_embedding = embedding_model.encode(request.message)

    # search the database for the closest stored information
    with psycopg.connect(os.getenv("DATABASE_URL")) as conn:
        register_vector(conn)
        results = conn.execute(
            "SELECT content FROM documents ORDER BY embedding <=> %s LIMIT 3;", (question_embedding,),
        ).fetchall()

    # put the retreived content into a string
    context = "\n".join(row[0] for row in results)

    # make a prompt for the LLM that includes the string of info that will subequently be used to make the full prompt
    system_prompt = (
        "Answer the user's question with the context provided below. "
        "If the context is not relevant to the question, say so.\n\n"
        f"Context:\n{context}\n\n"
    )

    # ask the LLM the question along with the context
    completion = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": request.message},
        ],        
    )
    reply = completion.choices[0].message.content
    return {"reply": reply}


