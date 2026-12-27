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
yolotemplate = json.load(open("yolo.json"))
ussrpath= servicekey["pathes"] 
key = servicekey["hcai"]
prfmodel = servicekey["prefermodel"]

client = OpenRouter(
    api_key=key,
    server_url="https://ai.hackclub.com/proxy/v1",
)



def responseais(ussrtext):
    trees = subprocess.run(f"cd {ussrpath} && ls -l", shell=True)
    

    prompt = f"{ussrtext} always response in a json like in the {template} everything is in json formed and no text output of it heres the explanation: response= explain what you make which would be read by the human, codetobeinputted= if user wants to make a project fill this with the code to make, codetype= in the code to be inputted what type of langguage do you write? input in more string if you make more than 1 make it like 'langguage one, langguage two', codename= well the name of the code you wrote, so it would be saved as is!, codemany= how many code you write? for making things easyer in database later, terminalyorno= type 0 if no and 5 if yes, you dentt get the response rightaway but will be sent in next messages, terminaloptional= the command for the terminal, for a directory heres the folder that you gonna work with {trees}"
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
    types = data["codetype"]

    if data["terminalyorno"] > 2:
            workspace = (Path(__file__).parent / ussrpath).resolve()
            workspace.mkdir(parents=True, exist_ok=True)
            process = subprocess.run(
                        term,
                        shell=True,
                        cwd=workspace,
                        capture_output=True,
                        text=True
                        )

            result = process.stdout
            with open("logs.json", "w", encoding="utf-8") as logss:
                json.dump(result, logss, indent=4)


    for ame, cod, tipesss in zip(names, codess, types, strict=True):
        pathes = (workspace / ame).resolve()
        if not pathes.is_relative_to(workspace):
            raise ValueError("Invalid file path")

    pathes.parent.mkdir(parents=True, exist_ok=True)



    with open(pathes, "w", encoding="utf-8") as fff:
        fff.write(cod.strip())
        
    with open("logses.json", "w", encoding="utf-8") as logses:
                    json.dump(loadser, logses, indent=4)
         
    return rspnse, tokenin, tokencomp,tokentt

def yolo(ussr):
    trees = subprocess.run(f"cd {ussrpath} && ls -l", shell=True)

      
    prompt = f"{ussr} always response in a json like in the {template} everything is in json formed and no text output of it heres the explanation: response= explain what you make which would be read by the human, codetobeinputted= if user wants to make a project fill this with the code to make, codetype= in the code to be inputted what type of langguage do you write? input in more string if you make more than 1 make it like 'langguage one, langguage two', codename= well the name of the code you wrote, so it would be saved as is!, codemany= how many code you write? for making things easyer in database later, terminalyorno= type 0 if no and 5 if yes, you dentt get the response rightaway but will be sent in next messages, terminaloptional= the command for the terminal, for a directory heres the folder that you gonna work with {trees}"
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
    types = data["codetype"]
    trtrtfrt = response.choices[0].message.content.current

    while trtrtfrt != 5:
        if data["terminalyorno"] > 2:
            workspace = (Path(__file__).parent / ussrpath).resolve()
            workspace.mkdir(parents=True, exist_ok=True)
            process = subprocess.run(term, shell=True, cwd=workspace, capture_output=True,text=True)

            result = process.stdout
            with open("logs.json", "w", encoding="utf-8") as logss:
                json.dump(result, logss, indent=4)


    for ame, cod, tipesss in zip(names, codess, types, strict=True):
        pathes = (workspace / ame).resolve()
        if not pathes.is_relative_to(workspace):
            raise ValueError("Invalid file path")

    pathes.parent.mkdir(parents=True, exist_ok=True)



    with open(pathes, "w", encoding="utf-8") as fff:
        fff.write(cod.strip())
        
    with open("logses.json", "w", encoding="utf-8") as logses:
                    json.dump(loadser, logses, indent=4)
        


    