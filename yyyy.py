from provider import provider
from provider import chat
import json
from provider import provkeycheck

tttttttt = provkeycheck()

fff = json.load(open("prfmodel.json"))
ffff = fff["prfmodel"]
ttt = provider
prompt = "hello"
ttttt = chat(prompt, ttt, ffff)
print(tttttttt)
print(ttttt)