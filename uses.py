import main
import sqlite3
from main import yolo
import pathlib
from pathlib import Path


def session(prompt):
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

    def dbtksession(fth: str) -> Path:
        parent = Path(fth).parent
        suff = Path(fth).suffix

        cm = int(Path(fth).stem)

        while (parent / f"{cm}{suff}").exists():
            cm += 1
        return parent / f"{cm}{suff}"

    tkns = dbsession("1a.db")
    sessionname= tkns

    wrte = sqlite3.connect(f"{tkns}")
    edt = wrte.cursor()

    edt.execute("""CREATE TABLE IF NOT EXISTS messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        tokenin TEXT NOT NULL, tokencomp TEXT NOT NULL, tokencomp TEXT NOT NULL,
                        tokentt TEXT NOT NULL)""")

    def tksm(tokenin, tokencomp, tokentt):
        wrte.execute("INSERT INTO messages (tokenin, tokencomp, tokentt) VALUES (?, ?)",(tokenin, tokencomp, tokentt))
    

    def sm(sender, content):
        write.execute("INSERT INTO messages (sender, content) VALUES (?, ?)",(sender, content))

        def dbyolo(prompt):
            sm("user", prompt)
            rspnse, tokenin, tokencomp,tokentt = main.yolo(prompt()[0])
            sm("AI", rspnse)

            tksm(tokenin, tokencomp, tokentt)

            return rspnse
            

