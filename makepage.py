import sqlite3
import html

db = sqlite3.connect("research.db")
rows = db.execute("SELECT topic, answer, saved_on FROM research ORDER BY id DESC").fetchall()
db.close()

cards = []
for topic, answer, saved_on in rows:
    cards.append("<div class='card'><h2>" + html.escape(topic) + "</h2><small>" + saved_on + "</small><p>" + html.escape(answer) + "</p></div>")

style = "body{font-family:Arial;background:#f4f4f4;max-width:800px;margin:auto;padding:20px}h1{text-align:center}.card{background:white;padding:15px;margin:15px 0;border-radius:8px}small{color:gray}p{white-space:pre-wrap}"

page = "<!DOCTYPE html><html><head><meta charset='utf-8'><title>My Research Notes</title><style>" + style + "</style></head><body><h1>My Research Notes</h1>" + "".join(cards) + "</body></html>"

open("results.html", "w", encoding="utf-8").write(page)
print("Done! Now open results.html")