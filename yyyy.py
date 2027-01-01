from provider import provider
from provider import chat
import json
from provider import provkeycheck
from provider import aicalling

fromfff = json.load(open("json/key.json"))
model = fromfff["prfmodel"]
prompt = "hello who are you"
ttttt = aicalling(prompt, model)
print(ttttt.choices[0].message.content)