import json

with open("output.json", "r", encoding="utf-8") as file:
    data = json.load(file)

cde = data["codetobeinputted"]

with open("generated_script.py", "w", encoding="utf-8") as file:
    file.write(cde)



print(data["response"])
print(data["codename"])
print(data["terminaloptional"])
print(data["codetobeinputted"])