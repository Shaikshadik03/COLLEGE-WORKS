import os
import requests

API_KEY = os.getenv("GROQ_API_KEY", "")
url = "https://api.groq.com/openai/v1/chat/completions"
headers = {"Authorization": f"Bearer {API_KEY}"}

history = [
    {"role": "system", "content": "You are Shadik's friend. Reply short, casual, with emojis. Talk straight, no long lectures."}
]

while True:
    q = input("Shadik: ")
    if q == "bye":
        break
    if q == "":
        continue

    history.append({"role": "user", "content": q})

    data = {
        "model": "qwen/qwen3.8-27b",
        "messages": history
    }
    r = requests.post(url, headers=headers, json=data)
    answer = r.json()["choices"][0]["message"]["content"]
    print("AI:", answer)

    history.append({"role": "assistant", "content": answer})
