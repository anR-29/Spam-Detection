import csv
import sqlite3

db = sqlite3.connect("spam_project.sqlite")

results = db.execute("""
    SELECT label,
           COUNT(*) AS message_count,
           ROUND(AVG(LENGTH(message)), 1) AS avg_characters
    FROM messages
    GROUP BY label
""")

with open("message_summary.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["label", "message_count", "avg_characters"])
    writer.writerows(results)

db.close()
