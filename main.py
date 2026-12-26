import subprocess
import json
import OpenRouter
import json
import sqlite3
from pydantic import BaseModel
from fastapi import BaseModel
import uvicorn
from pathlib import Path

servicekey = json.load(open("key.json"))
template = json.load(open("prompt.json"))

key = servicekey["hcai"]
prfmodel = servicekey["prefermodel"]


client = OpenRouter(
    api_key="key",
    server_url="https://ai.hackclub.com/proxy/v1",
)

def response(ussrtext):
    

    prompt = f"{ussrtext} always response in a json like in the {template} everything is in json formed and no text output of it heres the explanation: response= explain what you make which would be read by the human, codetobeinputted= if user wants to make a project fill this with the code to make, codetype= in the code to be inputted what type of langguage do you write? input in more string if you make more than 1 make it like 'langguage one, langguage two', codename= well the name of the code you wrote, so it would be saved as is!, codemany= how many code you write? for making things easyer in database later, terminalyorno= type 0 if no and 5 if yes, you dentt get the response rightaway but will be sent in next messages, terminaloptional= the command for the terminal"
    rsponse = client.chat.send(
        model= prfmodel,
        messages=[{"role": "user", "content": prompt}],
    )
    response = rsponse.choices[0].message.content.response
    term = rsponse.choices[0].message.content.terminaloptional
    tokenin = response.usage.prompt_token
    tokencomp = response.usage.compleyion_tokens
    tokentt = response.usage.total_tokens


    if rsponse.choices[0].message.content.terminalyorno > 2:
        subprocess.run(term)

    if rsponse.choices[0].message.content.codemany < 1.1:
        printables = json.loads(rsponse.choices[0].message.content.codetobeinputted)
        savables = printables["codetobeinputted"]

        cleannm = Path(rsponse.choices[0].message.content.codename["codename"]).stem

        with open({cleannm}, "w") as fll:
            fll.write(savables.strip())

        return response, tokenin, tokencomp,tokentt

    cdname= rsponse.choices[0].message.content.codename
    duamd = rsponse.choices[0].message.content.codetobeinputted

    for i in range(rsponse.choices[0].message.content.codemany + 1):
        svble = duamd["codetobeinputted"]
        nmes = cdname["codename"]

        with open({nmes[i]}, "w") as fil:
            fil.write(svble.strip())               





    return response, tokenin, tokencomp,tokentt