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

def embed(text):
        reply = client.embeddings.create(model="gemini-embedding-001", input=text)
        return reply.data[0].embedding[:768]

for r in RULES:
    text = r["title"]+" "+r["text"]
    r["embeddings"]=embed(text)

with open("rulebook.json","w",encoding="utf-8") as f:
      json.dump(RULES, f, indent=4)