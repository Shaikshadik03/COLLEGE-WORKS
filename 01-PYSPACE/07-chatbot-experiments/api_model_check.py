import os
import requests

API_KEY = os.getenv("GROQ_API_KEY", "")
r = requests.get("https://api.groq.com/openai/v1/models", headers={"Authorization": f"Bearer {API_KEY}"})
for m in r.json().get("data", []):
    print(m["id"])
