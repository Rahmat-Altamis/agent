import main
import sqlite3
from main import yolo
import pathlib
from pathlib import Path

def dbsession(fth: str) -> Path:
    parent = Path(fth).parent
    suff = Path(fth).suffix

    cm = int(Path(fth).stem)

    while (parent / f"{cm}{suff}").exists():
        cm += 1
    return parent / f"{cm}{suff}"

ns = dbsession("1.db")
sessionname= ns

write = sqlite3.connect(f"{ns}")
edit = write.cursor()

edit.execute("""CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sender TEXT NOT NULL, content TEXT NOT NULL)""")

def sm(sender, content):
    write.execute("INSERT INTO messages (sender, content) VALUES (?, ?)",(sender, content))



prompt = input("prompt")
sm("user", prompt)
response = main.yolo(input()[0])
sm("AI", response)


print(response)


