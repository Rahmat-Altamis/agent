from uses import sesssions1
from uses import sesssions
from uses import cleanjson
with open("example.md", "r", encoding="utf-8") as file:
  content = file.read()

promptss = "roast my current pc condition"

tttt = sesssions(
    prompt=promptss,
    images=None,
    dbname="1.db",
    dbtk="1a.db"
)




print(tttt)
tttt = cleanjson()
print(tttt)