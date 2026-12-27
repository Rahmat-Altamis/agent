import subprocess
import json
from openrouter import OpenRouter
import json
import sqlite3
from pydantic import BaseModel
import uvicorn
import shlex
from pathlib import Path

servicekey = json.load(open("key.json"))
template = json.load(open("prompt.json"))

key = servicekey["hcai"]
prfmodel = servicekey["prefermodel"]

client = OpenRouter(
    api_key=key,
    server_url="https://ai.hackclub.com/proxy/v1",
)



def responseais(ussrtext):
    

    prompt = f"{ussrtext} always response in a json like in the {template} everything is in json formed and no text output of it heres the explanation: response= explain what you make which would be read by the human, codetobeinputted= if user wants to make a project fill this with the code to make, codetype= in the code to be inputted what type of langguage do you write? input in more string if you make more than 1 make it like 'langguage one, langguage two', codename= well the name of the code you wrote, so it would be saved as is!, codemany= how many code you write? for making things easyer in database later, terminalyorno= type 0 if no and 5 if yes, you dentt get the response rightaway but will be sent in next messages, terminaloptional= the command for the terminal"
    response = client.chat.send(
        model= prfmodel,
        messages=[{"role": "user", "content": prompt}],
    )
    loadser = response.choices[0].message.content
    data = json.loads(loadser)
    rspnse = data["response"]
    term = data["terminaloptional"]
    tokenin = response.usage.prompt_tokens
    tokencomp = response.usage.completion_tokens
    tokentt = response.usage.total_tokens
    codess = data["codetobeinputted"]
    names = data["codename"]
    []

    if data["terminalyorno"] > 2:
            process = subprocess.run(term,
                       capture_output=True,
                       text=True)

            result = process.stdout
            with open("logses.json", "w", encoding="utf-8") as logss:
                json.dump(result, logss, indent=4)


    if data["codemany"] < 1.1:
        printables = data["codetobeinputted"]
        savables = data["codetobeinputted"]

        cleannm = Path(data["codename"]).name

        with open(cleannm, "w") as fll:
            fll.write(savables.strip())

            

        return rspnse, tokenin, tokencomp,tokentt

    cdname= response.choices[0].message.content.codename
    duamd = response.choices[0].message.content.codetobeinputted

    for i in range(response.choices[0].message.content.codemany ):
        svble = duamd[i]
        nmes = cdname[i]

        with open(nmes, "w") as fil:
            fil.write(svble.strip())               





    return rspnse, tokenin, tokencomp,tokentt


