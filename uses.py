import main
import sqlite3
from main import yolo1
import pathlib
from pathlib import Path
import json
import subprocess
import requests
from main import trueagent
from main import yolo2
from main import responseais
from main import cntxmnger
from main import tokenvalid
import re

gghy = json.load(open("json/key.json"))
keyeeees = gghy["hcai"]
def dbsession(fth: str):
        parent = Path(fth).parent
        suff = Path(fth).suffix

        cm = int(Path(fth).stem)

        while (parent / f"{cm}{suff}").exists():
            cm += 1
        return parent / f"{cm}{suff}"

def dbtksessionsss(fth: str):
    path = Path(fth)
    parent = path.parent
    suff = path.suffix

    match = re.match(r"(\d+)(.*)", path.stem)

    cm = int(match.group(1))
    suffix = match.group(2)

    while (parent / f"{cm}{suffix}{suff}").exists():
        cm += 1

    return parent / f"{cm}{suffix}{suff}"



ns = dbsession("1.db")
sessionname= ns

write = sqlite3.connect(f"{ns}")
edit = write.cursor()

edit.execute("""CREATE TABLE IF NOT EXISTS messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        sender TEXT NOT NULL, content TEXT NOT NULL)""")

def dbtksession(fthtk: str) -> Path:
        parents= Path(fthtk).parent
        sufftk = Path(fthtk).suffix

        cmtk = int(Path(fthtk).stem)

        while (parents/ f"{cmtk}{sufftk}").exists():
            cmtk += 1
        return parents/ f"{cmtk}{sufftk}"

tkns = dbtksessionsss("1a.db")
sessionname= tkns

wrte = sqlite3.connect(f"{tkns}")
edt = wrte.cursor()

edt.execute("""CREATE TABLE IF NOT EXISTS messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        tokenin TEXT NOT NULL, tokencomp TEXT NOT NULL,
                        tokentt TEXT NOT NULL)""")



            
def sesssions(prompt, images, dbname, dbtk,):
    global write, wrte, ns,tkns
#    cevname = json.load(open("json/convename.json"))
#    n = 1
#    convoname = cevname(["names"][n])
    rspnssssss = tokenvalid()
    if rspnssssss == 0:
        return("token in valid")

    if dbname is not None:
        global ns
        ns = dbname
        write = sqlite3.connect(f"{ns}")
        edit = write.cursor()

        edit.execute("""messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        sender TEXT NOT NULL, content TEXT NOT NULL)""")

        global tkns
        tkns = dbtk
        writeddd = sqlite3.connect(f"{ns}")
        edddd = writeddd.cursor()

        edt.execute("""messages (id INTEGER PRIMARY KEY AUTOINCREMENT,           tokenin TEXT NOT NULL, tokencomp TEXT NOT NULL,
                                tokentt TEXT NOT NULL)""")



    elif dbname is None:
        global nt
        nt = dbsession("1.db")

        write = sqlite3.connect(f"{nt}")
        edit = write.cursor()

        edit.execute("""CREATE TABLE IF NOT EXISTS messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        sender TEXT NOT NULL, content TEXT NOT NULL)""")
        global tknsa
        tknsa = dbtksessionsss("1a.db")

        wrte = sqlite3.connect(f"{tknsa}")
        edt = wrte.cursor()

        edt.execute("""CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY AUTOINCREMENT,           tokenin TEXT NOT NULL, tokencomp TEXT NOT NULL,
                        tokentt TEXT NOT NULL)""")

    def tksm(tokenin, tokencomp, tokentt):
        wrte.execute("INSERT INTO messages (tokenin, tokencomp, tokentt) VALUES (?, ?, ?)",(tokenin, tokencomp, tokentt))
        wrte.commit()
    

    def sm(sender, content):
        write.execute("INSERT INTO messages (sender, content) VALUES (?, ?)",(sender, content))
        write.commit()
    sm("user", prompt)
    rspnse, tokenin, tokencomp,tokentt = main.trueagent(prompt, images, dbname, dbtk)
    sm("AI", rspnse)

    tksm(tokenin, tokencomp, tokentt)

    if dbname is None and dbtk is None:
        return rspnse, nt, tknsa

    else:
        return rspnse 
    


def clear(dbname, dbtkname):
    wr = sqlite3.connect(dbname)
    wddeded = sqlite3.connect(dbtkname)
    erede = wr.cursor()

    erede.execute("DELETE FROM messages")
    wr.commit()
    erede.execute("VACUUM")
    wr.close()

    trtr = wddeded.cursor()
    trtr.execute("DELETE FROM messages")
    wddeded.commit()
    trtr.execute("VACUUM")
    wddeded.close()

    rttrn="CLEANED!"
    return rttrn

def sesssions1(prompt, dbname, dbtk):
    global write, wrte, ns, tkns

    rspnssssss = tokenvalid()
    if rspnssssss == 0:
        return "token in valid"

    if dbname is not None:
        ns = dbname
        tkns = dbtk

        write = sqlite3.connect(ns)
        wrte = sqlite3.connect(tkns)

    else:
        nt = dbsession("1.db")
        tknsa = dbtksessionsss("1a.db")

        write = sqlite3.connect(nt)
        wrte = sqlite3.connect(tknsa)

        edit = write.cursor()
        edit.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender TEXT NOT NULL,
                content TEXT NOT NULL
            )
        """)

        edt = wrte.cursor()
        edt.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tokenin TEXT NOT NULL,
                tokencomp TEXT NOT NULL,
                tokentt TEXT NOT NULL
            )
        """)

    def tksm(tokenin, tokencomp, tokentt):
        wrte.execute("""
            INSERT INTO messages (tokenin, tokencomp, tokentt)
            VALUES (?, ?, ?)
        """, (tokenin, tokencomp, tokentt))
        wrte.commit()

    def sm(sender, content):
        write.execute("""
            INSERT INTO messages (sender, content)
            VALUES (?, ?)
        """, (sender, content))
        write.commit()

    sm("user", prompt)

    rspnse, tokenin, tokencomp, tokentt = yolo2(prompt)

    sm("AI", rspnse)
    tksm(tokenin, tokencomp, tokentt)

    if dbname is None and dbtk is None:
        return rspnse, nt, tknsa

    return rspnse



def clear(dbname, dbtkname):
    wr = sqlite3.connect(dbname)
    wddeded = sqlite3.connect(dbtkname)
    erede = wr.cursor()

    erede.execute("DELETE FROM messages")
    wr.commit()
    erede.execute("VACUUM")
    wr.close()

    trtr = wddeded.cursor()
    trtr.execute("DELETE FROM messages")
    wddeded.commit()
    trtr.execute("VACUUM")
    wddeded.close()

    rttrn="CLEANED!"
    return rttrn



def changeprofider(urlink, keyes, model):
    servicekey = json.load(open("json/key.json"))
    modelist = json.load(open("json/models.json"))
    key = servicekey["hcai"]
    global mdfffrfrf
    mdfffrfrf = modelist["model"]
    if model is None:
        model = servicekey["prefermodel"]

    if model not in mdfffrfrf:
         global ffffffff
         ffffffff = "model is probably not valid you could update models.json do avoid this"

    with open("json/key.json", "r", encoding="utf-8") as ftt:
        ttt = json.load(ftt)

        if keyes is None:
            ttt["url"] = urlink
            ttt["prefermodel"] = model

        if urlink is None:
            ttt["hcai"]=keyes
            ttt["model"]=model

        if model is None:
             ttt["hcai"]=keyes
             ttt["url"] = urlink

        if keyes and urlink is None:
             ttt["model"]=model
        if keyes and model is None:
            ttt["url"]=urlink

        if model and urlink is None:
            ttt["hcai"]=keyes

        if model and urlink and model is not None:
            ttt["hcai"] = keyes 
            ttt["url"] = urlink
            ttt["prefermodel"] = model

        with open("json/key.json", "w", encoding="utf-8") as file:
            json.dump(ttt, file, indent=4, ensure_ascii=False)

        secccucece = f"variable is inputted {ffffffff}"
        return secccucece
        
def modelupdt():
    rslt = subprocess.run(["curl https://ai.hackclub.com/proxy/v1/models"], capture_output=True, text=True)

    dt= rslt.json()

    models = {
    "model": [
        item["id"]
        for item in rslt["dt"]
    ]
    }

    
    with open("json/models.json", "w") as file:
        json.dump(models, file, indent=4)

def piano(m1, m2, m3):
    servicekey = json.load(open("json/model.json"))

    m1 = servicekey["m1"]
    m2= servicekey["m2"]
    m3= servicekey["m3"]

    if m1 or m2 or m3 not in mdfffrfrf:
        rffrfr= "model might not in database and could invite an error if you think this is a mistake update the models database"
        

    with open("json/model.json", "w") as file:
        json.dump(m1, m2, m3, file, indent=4)
    ttttt = f"model setted for m1 m2 and m3{rffrfr}"
    return ttttt


def sessopmcontextmanager(dbname):
    conn = sqlite3.connect(f"{dbname}")
    conn.row_factory = sqlite3.Row
    cefdef = conn.cursor()

    cefdef.execute("SELECT id, sender, content FROM messages ORDER BY id ASC")

    rt = [dict(row) for row in cefdef.fetchall()]
    conn.close()

    jsn = json.dumps(rt, indent=4)

    return jsn

def tokenmanaher(dbtkname):
    conn = sqlite3.connect(f"{dbtkname}")
    conn.row_factory = sqlite3.Row
    fgh = conn.cursor

    fgh.execute("SELECT id, tokenin, tokencomp, tokentt FROM messages ORDER BY id")

    rw = [dict(row) for row in fgh.fetchall()]
    conn.close

    jsn = json.dumps(rw, indent=4)

    return jsn

def maxtokenusage(token=None):

    if token is None:
        tddd = 1000000000000
        with open("json/key.json", "r", encoding="utf-8") as file:
            servicekey = json.load(file)

        servicekey["tokens"] = tddd

        with open("json/key.json", "w", encoding="utf-8") as foe:
            json.dump(servicekey, foe, indent=4)

        return f"token set to  {tddd}"

    with open("json/key.json", "r", encoding="utf-8") as file:
        servicekey = json.load(file)

    servicekey["tokens"] = token

    with open("json/key.json", "w", encoding="utf-8") as file:
        json.dump(servicekey, file, indent=4)

    return f"token max set to {token}"

def cleanjson():
    with open("json/yolologs.json", "r", encoding="utf-8") as file:
        servicekey = json.load(file)

    servicekey["stdin"] = ""
    servicekey["rtrncode"] = ""
    servicekey["returncode"] = ""
    servicekey["stderr"] = ""
    servicekey["stdout"] = ""

    with open("json/yolologs.json", "w", encoding="utf-8") as file:
        json.dump(servicekey, file, indent=4)

    return "cleaned json logs"











