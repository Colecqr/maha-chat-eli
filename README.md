**MAHA CHAT**

Currently, this is an MVP level LLM wrapper with basic RAG using Docker, Postres, and pgvector.
The LLM API is from Openrouter, which offers a variety of models. The model can be changed in main.py line 61. The model currently in use is "nvidia/nemotron-3-ultra-550b-a55b:free"
Because this is at the MVP stage, there is currently only a dummy knowledge base in seed.py on lines 14-18:

    "The Eiffel Tower is located in Paris, France.",
    "Photosynthesis is how plants convert sunlight into energy.",
    "The Python programming language was created by Guido van Rossum.",
    "Mount Everest is the tallest mountain above sea level.",
    "Honey stored properly can last for thousands of years without spoiling.",