import sqlite3

db = sqlite3.connect("spam_project.sqlite")

with db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            label TEXT,
            message TEXT
        )
    """)
    db.execute("DELETE FROM messages")

    with open("SMSSpamCollection", encoding="utf-8") as file:
        for line in file:
            label, message = line.split("\t", 1)
            db.execute(
                "INSERT INTO messages (label, message) VALUES (?, ?)",
                (label, message.rstrip("\n")),
            )

db.close()
print("Messages loaded.")
