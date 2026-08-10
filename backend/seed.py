import os
from dotenv import load_dotenv
import psycopg 
from pgvector.psycopg import register_vector 
from sentence_transformers import SentenceTransformer

load_dotenv()

print("Loading the embedding model, this may take a minute the first time")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Dummy knowledge base
documents = [
    "The Eiffel Tower is located in Paris, France.",
    "Photosynthesis is how plants convert sunlight into energy.",
    "The Python programming language was created by Guido van Rossum.",
    "Mount Everest is the tallest mountain above sea level.",
    "Honey stored properly can last for thousands of years without spoiling.",
]

with psycopg .connect(os.getenv("DATABASE_URL")) as conn:

    conn.execute("CREATE EXTENSION IF NOT EXISTS vector;")
    register_vector(conn)


    conn.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id bigserial PRIMARY KEY,
            content text,
            embedding vector(384)
        );
    """)

    conn.execute("DELETE FROM documents;")

    for text in documents:
        embedding = model.encode(text)
        conn.execute(
            "INSERT INTO documents (content, embedding) VALUES (%s, %s);", (text, embedding),
        )

print("Seeded", len(documents), "documents.")