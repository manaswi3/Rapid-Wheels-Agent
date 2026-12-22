import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()   # reads your key from the .env file
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

RULES = json.load(open("rulebook.json", encoding="utf-8"))
SAVED = json.load(open("question_embed.json", encoding="utf-8"))

def embed(text):
    if text not in SAVED:      # ask the service only once for each text
        reply = client.embeddings.create(model="gemini-embedding-001", input=text)
        SAVED[text] = reply.data[0].embedding[:768]
    return SAVED[text]

def size(a):
    total = 0
    for x in a:
        total = total + x * x
    return total ** 0.5

def close(a, b):
    # the bigger the result, the closer the two meanings (1 = identical)
    dot = 0
    for i in range(len(a)):
        dot = dot + a[i] * b[i]
    return dot / (size(a) * size(b))

def meaning_search(question, passages, top=3):
    q = embed(question)
    scored = []
    for i in range(len(passages)):
        scored.append([close(q, passages[i]["embeddings"]), i])
    scored.sort(reverse=True)      # closest first
    found = []
    for s, i in scored[:top]:
        found.append(passages[i])
    return found