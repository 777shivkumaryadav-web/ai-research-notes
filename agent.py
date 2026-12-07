import sqlite3
import time
from datetime import date
from google import genai

client = genai.Client()
topic = input("Topic: ")

models = ["gemini-3.1-flash-lite", "gemini-3.5-flash"]
prompt = f"Explain {topic} in simple words. Use plain text only. Do not use symbols like ** or ###."
answer = None

for attempt in range(3):
    for model in models:
        try:
            response = client.models.generate_content(model=model, contents=prompt)
            answer = response.text
            break
        except Exception:
            print("Failed with", model, "- trying again...")
    if answer:
        break
    time.sleep(10)

if answer is None:
    print("Google is busy right now. Please try again later.")
    raise SystemExit

print(answer)

db = sqlite3.connect("research.db")
db.execute("CREATE TABLE IF NOT EXISTS research (id INTEGER PRIMARY KEY, topic TEXT, answer TEXT, saved_on TEXT)")
db.execute("INSERT INTO research (topic, answer, saved_on) VALUES (?, ?, ?)", (topic, answer, str(date.today())))
db.commit()
count = db.execute("SELECT COUNT(*) FROM research").fetchone()[0]
print("\nSaved! Total topics saved:", count)
db.close()