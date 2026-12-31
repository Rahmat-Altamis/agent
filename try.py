from uses import sesssions
import json
with open("example.md", "r", encoding="utf-8") as file:
  content = file.read()

promptss = "roast my pc spec currently"

tttt = sesssions(
    prompt=promptss,
    images=None,
    dbname="1.db",
    dbtk="1a.db"
)




print(tttt)