from uses import sesssions1
from uses import sesssions
with open("example.md", "r", encoding="utf-8") as file:
  content = file.read()

promptss = "roast my pc spec currently"

tttt = sesssions1(
    prompt=promptss,
    dbname="1.db",
    dbtk="1a.db"
)




print(tttt)