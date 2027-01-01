import subprocess
import json
from openrouter import OpenRouter
import json
import sqlite3
from pydantic import BaseModel
import uvicorn
import shlex
from pathlib import Path
import os
import requests
import requests
import base64
from openai import OpenAI


servicekey = json.load(open("json/key.json"))
template = json.load(open("json/prompt.json"))
yolotemplate = json.load(open("json/yolo.json"))
model = json.load(open("json/model.json"))
pdfmodel = model["pdfmodel"]
ussrpath= servicekey["pathes"] 
key = servicekey["hcai"]
prfmodel = servicekey["prefermodel"]
tokebnsss = servicekey["tokens"]
urllllll = servicekey["url"]


client = OpenRouter(
    api_key=key,
    server_url=urllllll,
)

worker2 = OpenRouter(
    api_key=key,
    server_url=urllllll,
)

worker1 = OpenRouter(
    api_key=key,
    server_url=urllllll,
)

def convename(prompt):
    prompt = f"make a 3 word conversation name from {prompt} return in a string"

    responseais = client.chat.send(
          model= "prime-intellect/intellect-4:free",
          messages=[{"role": "user", "content": prompt}]
    )
    return responseais.choices[0].message.content

def tokenvalid():
    payload = '{"model": "prime-intellect/intellect-4:free","messages": [{"role": "user", "content": "Hello!"}]}'
    result = subprocess.run(
        ["curl", "-s", urllllll,
        "-H", f"Authorization: Bearer {key}",
        "-H", "Content-Type: application/json",
        "-d", payload],
        capture_output=True, text=True,
        )
    return 1 if result.returncode == 0 and '"error"' not in result.stdout else 0

def dbsession(fth: str) -> Path:
        parent = Path(fth).parent
        suff = Path(fth).suffix

        cm = int(Path(fth).stem)

        while (parent / f"{cm}{suff}").exists():
            cm += 1
        return parent / f"{cm}{suff}"

def responseais(ussrtext):
    trees = subprocess.run(f"cd {ussrpath} && ls -l", shell=True, capture_output=True, text=True)
    

    prompt = f"{ussrtext} always response in a json like in the {template} everything is in json formed and no text output of it heres the explanation: response= explain what you make which would be read by the human, codetobeinputted= if user wants to make a project fill this with the code to make, codetype= in the code to be inputted what type of langguage do you write? input in more string if you make more than 1 make it like 'langguage one, langguage two', codename= well the name of the code you wrote, so it would be saved as is!, codemany= how many code you write? for making things easyer in database later, terminalyorno= type 0 if no and 5 if yes, you dentt get the response rightaway but will be sent in next messages, terminaloptional= the command for the terminal, for a directory heres the folder that you gonna work with {trees.stdout}"
    response = client.chat.send(
        model= prfmodel,
        messages=[{"role": "user", "content": prompt}],
        max_tokens= tokebnsss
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
            pass

            for ame, cod, tipess in zip(codess, names, types, strict=True):
                    pathes = (workspace / ame).resolve()
                    if not pathes.is_relative_to(workspace):
                        raise ValueError("Invalid file path")
            
                    pathes.parent.mkdir(parents=True, exist_ok=True)
            
            
            
                    with open(pathes, "w", encoding="utf-8") as fff:
                        fff.write(cod.strip())

            if isinstance(term, list):
                term = "&&".join(term)
            process = subprocess.run(term, shell=True, cwd=workspace, capture_output=True, text=True)
            result = process.stdout
            with open("json/logs.json", "w", encoding="utf-8") as logss:
                          json.dump(result, logss, indent=4)
                    
            with open("json/logses.json", "w", encoding="utf-8") as logses:
                                json.dump(loadser, logses, indent=4)
                     
            return rspnse, tokenin, tokencomp,tokentt

    return rspnse, tokenin, tokencomp,tokentt



def encode_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def sendimahes(image):
    image_data = encode_image(f"{image}")
    skey = json.load(open("json/model.json"))
    ggg = skey.get("image") or skey.get("pdfmodel") or prfmodel
    response = requests.post(
    urllllll,
    headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json"
    },
    json={
        "model": ggg,
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": "describe this image in detailed orientation"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}"
                    }
                }
            ]
        }]
        }
    )

    result = response.json()
    rtrt = (result["choices"][0]["message"]["content"])

    return rtrt

def yolo1(ussr):
    workspace = (Path(__file__).parent / ussrpath).resolve()
    workspace.mkdir(parents=True, exist_ok=True)

    for _step in range(5):
            slog = json.load(open("json/yolologs.json"))
            logssssss = json.load(open("json/yolo.json"))
            stout = slog["stdout"]
            ster = slog["stderr"]
            rtrn = slog["rtrncode"]
            stdin = slog["stdin"]


            prmpt = f"install the library from the {ussr} list,response in the same format as {logssssss} with the error in previous run in {stout} and then {ster}, {rtrn}, {stdin} response always in json format"

            response = client.chat.send(
                 model = prfmodel,
                 messages=[{"role": "user", "content": prmpt}],
                 max_tokens= tokebnsss
            )

            ldser = response.choices[0].message.content
            dts = json.loads(ldser)
            rspnse = dts["response"]
            hlogs = dts["logs"]
            trmnl = dts["terminal"]
            lgs =  dts["logses"]
            crnt = dts["current"]
            ctbi = dts["codetobeinputted"]
            cdnm = dts["codename"]
            tyon = dts["terminalyorno"]
            tokenin = response.usage.prompt_tokens
            tokencomp = response.usage.completion_tokens
            tokentt = response.usage.total_tokens
        
            pass

            if tyon > 2:
                if isinstance(trmnl, str):
                      trmnl = [trmnl]
                if isinstance(trmnl, list):
                    trmnl = "&&".join(trmnl)
                    result = subprocess.run(trmnl ,shell=True, cwd=workspace, capture_output=True, text=True)

                    daa = json.load(open("json/yolologs.json"))
                    daa["stdout"].append(result.stdout)
                    daa["stderr"].append(result.stderr)
                    daa["returncode"].append(result.returncode)
                    daa["rtrncode"].append(result.returncode)

                    with open("json/yolologs.json", "w", encoding="utf-8") as fes:
                         json.dump(daa, fes, indent=4, ensure_ascii=False)

            for ame, cod, in zip(cdnm, ctbi, strict=True):
                    pathes = (workspace / ame).resolve()
                    if not pathes.is_relative_to(workspace):
                        raise ValueError("Invalid file path")
            
                    pathes.parent.mkdir(parents=True, exist_ok=True)
            
            
            
                    with open(pathes, "w", encoding="utf-8") as fff:
                        fff.write(cod.strip())
                    
            with open("json/logses.json", "w", encoding="utf-8") as logses:
                                json.dump(ldser, logses, indent=4)
            if crnt == 5:
                break

    return rspnse, tokenin, tokencomp,tokentt

def yolo3(ussr):
    workspace = (Path(__file__).parent / ussrpath).resolve()
    workspace.mkdir(parents=True, exist_ok=True)

    for _step in range(5):
            slog = json.load(open("json/yolologs.json"))
            logssssss = json.load(open("json/yolo.json"))
            stout = slog["stdout"]
            ster = slog["stderr"]
            rtrn = slog["rtrncode"]
            stdin = slog["stdin"]


            prmpt = f"{ussr} response in the same format as {logssssss} with the error in previous run in {stout} and then {ster}, {rtrn}, {stdin} response always in json format"

            response = client.chat.send(
                 model = prfmodel,
                 messages=[{"role": "user", "content": prmpt}],
                 max_tokens= tokebnsss
            )

            ldser = response.choices[0].message.content
            dts = json.loads(ldser)
            rspnse = dts["response"]
            hlogs = dts["logs"]
            trmnl = dts["terminal"]
            lgs =  dts["logses"]
            crnt = dts["current"]
            ctbi = dts["codetobeinputted"]
            cdnm = dts["codename"]
            tyon = dts["terminalyorno"]
            tokenin = response.usage.prompt_tokens
            tokencomp = response.usage.completion_tokens
            tokentt = response.usage.total_tokens
        
            pass

            if tyon > 2:
                if isinstance(trmnl, str):
                      trmnl = [trmnl]
                if isinstance(trmnl, list):
                    trmnl = "&&".join(trmnl)
                    result = subprocess.run(trmnl ,shell=True, cwd=workspace, capture_output=True, text=True)

                    daa = json.load(open("json/yolologs.json"))
                    daa["stdout"].append(result.stdout)
                    daa["stderr"].append(result.stderr)
                    daa["returncode"].append(result.returncode)
                    daa["rtrncode"].append(result.returncode)

                    with open("json/yolologs.json", "w", encoding="utf-8") as fes:
                         json.dump(daa, fes, indent=4, ensure_ascii=False)

            for ame, cod, in zip(cdnm, ctbi, strict=True):
                    pathes = (workspace / ame).resolve()
                    if not pathes.is_relative_to(workspace):
                        raise ValueError("Invalid file path")
            
                    pathes.parent.mkdir(parents=True, exist_ok=True)
            
            
            
                    with open(pathes, "w", encoding="utf-8") as fff:
                        fff.write(cod.strip())
                    
            with open("json/logses.json", "w", encoding="utf-8") as logses:
                                json.dump(ldser, logses, indent=4)
            if crnt == 5:
                break

    return rspnse, tokenin, tokencomp,tokentt

def yolo2(ussr):
    workspace = (Path(__file__).parent / ussrpath).resolve()
    workspace.mkdir(parents=True, exist_ok=True)

    for _step in range(5):
            slog = json.load(open("json/yolologs.json"))
            logssssss = json.load(open("json/yolo.json"))
            stout = slog["stdout"]
            ster = slog["stderr"]
            rtrn = slog["rtrncode"]
            stdin = slog["stdin"]


            prmpt = f"{ussr} response in the same format as {logssssss} with the error in previous run in {stout} and then {ster}, {rtrn}, {stdin} response always in json format"

            response = client.chat.send(
                 model = prfmodel,
                 messages=[{"role": "user", "content": prmpt}],
                 max_tokens= tokebnsss
            )

            ldser = response.choices[0].message.content
            dts = json.loads(ldser)
            rspnse = dts["response"]
            hlogs = dts["logs"]
            trmnl = dts["terminal"]
            lgs =  dts["logses"]
            crnt = dts["current"]
            ctbi = dts["codetobeinputted"]
            cdnm = dts["codename"]
            tyon = dts["terminalyorno"]
            tokenin = response.usage.prompt_tokens
            tokencomp = response.usage.completion_tokens
            tokentt = response.usage.total_tokens
        
            pass

            if tyon > 2:
                if isinstance(trmnl, str):
                      trmnl = [trmnl]
                if isinstance(trmnl, list):
                    trmnl = "&&".join(trmnl)
                    result = subprocess.run(trmnl ,shell=True, cwd=workspace, capture_output=True, text=True)

                    daa = json.load(open("json/yolologs.json"))
                    daa["stdout"].append(result.stdout)
                    daa["stderr"].append(result.stderr)
                    daa["returncode"].append(result.returncode)
                    daa["rtrncode"].append(result.returncode)

                    with open("json/yolologs.json", "w", encoding="utf-8") as fes:
                         json.dump(daa, fes, indent=4, ensure_ascii=False)

            for ame, cod, in zip(cdnm, ctbi, strict=True):
                    pathes = (workspace / ame).resolve()
                    if not pathes.is_relative_to(workspace):
                        raise ValueError("Invalid file path")
            
                    pathes.parent.mkdir(parents=True, exist_ok=True)
            
            
            
                    with open(pathes, "w", encoding="utf-8") as fff:
                        fff.write(cod.strip())
                    
            with open("json/logses.json", "w", encoding="utf-8") as logses:
                                json.dump(ldser, logses, indent=4)
            if crnt == 5:
                break

    return rspnse, tokenin, tokencomp,tokentt

def agentnst(yl1, jb1, client, mdl1, tokebnsss, home, yolologsbake):
    slog = json.load(open(yl1))
    logssssss = json.load(open("json/yolo.json"))
    stout = slog["stdout"]
    ster = slog["stderr"]
    rtrn = slog["rtrncode"]
    stdin = slog["stdin"]
           
           
    prmpt = f"{jb1} response in the same format as {logssssss} with the error in previous run in {stout} and then {ster}, {rtrn}, {stdin} response always in json format"
           
    response = client.chat.send(
        model = mdl1,
        messages=[{"role": "user", "content": prmpt}],
        max_tokens= tokebnsss
    )
           
    ldser = response.choices[0].message.content
    dts = json.loads(ldser)
    rspnse1 = dts["response"]
    hlogs1 = dts["logs"]
    trmnl1 = dts["terminal"]
    lgs1 =  dts["logses"]
    crnt1 = dts["current"]
    ctbi1 = dts["codetobeinputted"]
    cdnm1 = dts["codename"]
    tyon = dts["terminalyorno"]
    tokenin1 = response.usage.prompt_tokens
    tokencomp1 = response.usage.completion_tokens
    tokentt1 = response.usage.total_tokens
                   
           
    if crnt1 == 5:
        return rspnse1, tokenin1, tokencomp1,tokentt1, hlogs1, trmnl1, lgs1, crnt1, ctbi1, cdnm1
                        
           
    if tyon > 2:
        if isinstance(trmnl1, list):
            trmnl = "&&".join(trmnl1)
            result = subprocess.run(trmnl ,shell=True, cwd=home, capture_output=True, text=True)
           
            daa = json.load(open("json/yolologs.json"))
            daa["stdout"].append(result.stdout)
            daa["stderr"].append(result.stderr)
            daa["returncode"].append(result.returncode)
           
            with open(yl1, "w", encoding="utf-8") as fes:
                json.dump(daa, fes, indent=4, ensure_ascii=False)
           
                for ame, cod, in zip(cdnm1, ctbi1, strict=True):
                    pathes = (home / ame).resolve()
                    if not pathes.is_relative_to(home):
                        raise ValueError("Invalid file path")
                       
                    pathes.parent.mkdir(parents=True, exist_ok=True)
                       
                       
                       
                    with open(pathes, "w", encoding="utf-8") as fff:
                               fff.write(cod.strip())
                               
                    with open(yolologsbake, "w", encoding="utf-8") as logses:
                                           json.dump(ldser, logses, indent=4)
                                
                return rspnse1, tokenin1, tokencomp1,tokentt1, hlogs1, trmnl1, lgs1, crnt1, ctbi1, cdnm1
            
            
    return rspnse1, tokenin1, tokencomp1,tokentt1, hlogs1, trmnl1, lgs1, crnt1, ctbi1, cdnm1



# Initialize Hack Club AI
hackclub = None


def search_web(query):
    response = requests.get(
        "https://search.hackclub.com/res/v1/web/search",
        params={
            "q": query,
            "count": 5,
        },
        headers={
            "Authorization": (
                f"Bearer {os.environ['HACK_CLUB_SEARCH_API_KEY']}"
            ),
        },
        timeout=30,
    )

    response.raise_for_status()
    return response.json()


def ask_with_search(questionss):
    # 1. Search the web
    search_results = search_web(question)

    # 2. Format search results
    results = search_results.get("web", {}).get("results", [])

    context = "\n\n".join(
        f"[{result.get('title', 'Untitled')}]"
        f"({result.get('url', '')})\n"
        f"{result.get('description', '')}"
        for result in results
    )

    # 3. Ask AI with search context
    global hackclub
    if hackclub is None:
        hackclub = OpenAI(
            api_key=os.environ["HACK_CLUB_AI_API_KEY"],
            base_url="https://ai.hackclub.com/proxy/v1",
        )

    response = hackclub.chat.completions.create(
        model="qwen/qwen3-32b",
        messages=[
            {
                "role": "system",
                "content": f"""You are a helpful assistant.Use the following web {questionss} results to answer questions accurately.Cite sources using Markdown links.Web search results:{context or 'No search results found.'}""",
            },
            {
                "role": "user",
                "content": questionss,
            },
        ],
    )

    return response.choices[0].message.content


# Example usage


def trmnl(yl1, jb1, client, mdl1, tokebnsss, home, yolologsbake):
    slog = json.load(open(yl1))
    logssssss = json.load(open("json/yolo.json"))
    stout = slog["stdout"]
    ster = slog["stderr"]
    rtrn = slog["rtrncode"]
    stdin = slog["stdin"]
           
           
    prmpt = f"install library in this list:{jb1} response in the same format as {logssssss} with the error in previous run in {stout} and then {ster}, {rtrn}, {stdin} response always in json format"
           
    response = client.chat.send(
        model = mdl1,
        messages=[{"role": "user", "content": prmpt}],
        max_tokens= tokebnsss
    )
           
    ldser = response.choices[0].message.content
    dts = json.loads(ldser)
    rspnse3 = dts["response"]
    hlogs3 = dts["logs"]
    trmnl3 = dts["terminal"]
    lgs3 =  dts["logses"]
    crnt3 = dts["current"]
    ctbi3 = dts["codetobeinputted"]
    cdnm3 = dts["codename"]
    tyon = dts["terminalyorno"]
    tokenin3 = response.usage.prompt_tokens
    tokencomp3 = response.usage.completion_tokens
    tokentt3  = response.usage.total_tokens
                   
           
    if crnt3 == 5:
        return rspnse3, tokenin3, tokencomp3,tokentt3, hlogs3, trmnl3, lgs3, crnt3, ctbi3, cdnm3
                        
           
    if tyon > 2:
        if isinstance(trmnl3, list):
            trmnl = "&&".join(trmnl3)
            result = subprocess.run(trmnl ,shell=True, cwd=home, capture_output=True, text=True)
           
            daa = json.load(open("json/yolologs.json"))
            daa["stdout"].append(result.stdout)
            daa["stderr"].append(result.stderr)
            daa["returncode"].append(result.returncode)
           
            with open(yl1, "w", encoding="utf-8") as fes:
                json.dump(daa, fes, indent=4, ensure_ascii=False)
           
                for ame, cod, in zip(cdnm3, ctbi3, strict=True):
                    pathes = (home / ame).resolve()
                    if not pathes.is_relative_to(home):
                        raise ValueError("Invalid file path")
                       
                    pathes.parent.mkdir(parents=True, exist_ok=True)
                       
                       
                       
                    with open(pathes, "w", encoding="utf-8") as fff:
                               fff.write(cod.strip())
                               
                    with open(yolologsbake, "w", encoding="utf-8") as logses:
                                           json.dump(ldser, logses, indent=4)
                                
                return rspnse3, tokenin3, tokencomp3,tokentt3, hlogs3, trmnl3, lgs3, crnt3, ctbi3, cdnm3

        
    return rspnse3, tokenin3, tokencomp3,tokentt3, hlogs3, trmnl3, lgs3, crnt3, ctbi3, cdnm3

def agtnst(yl1, jb1, client, mdl1, tokebnsss, home, yolologsbake):
    slog = json.load(open(yl1))
    logssssss = json.load(open("json/yolo.json"))
    stout = slog["stdout"]
    ster = slog["stderr"]
    rtrn = slog["rtrncode"]
    stdin = slog["stdin"]
           
           
    prmpt = f"{jb1} response in the same format as {logssssss} with the error in previous run in {stout} and then {ster}, {rtrn}, {stdin} response always in json format"
           
    response = client.chat.send(
        model = mdl1,
        messages=[{"role": "user", "content": prmpt}],
        max_tokens= tokebnsss
    )
           
    ldser = response.choices[0].message.content
    dts = json.loads(ldser)
    rspnse2 = dts["response"]
    hlogs2 = dts["logs"]
    trmnl2 = dts["terminal"]
    lgs2 =  dts["logses"]
    crnt2 = dts["current"]
    ctbi2 = dts["codetobeinputted"]
    cdnm2 = dts["codename"]
    tyon = dts["terminalyorno"]
    tokenin2 = response.usage.prompt_tokens
    tokencomp2 = response.usage.completion_tokens
    tokentt2  = response.usage.total_tokens
                   
           
    if crnt2 == 5:
        return rspnse2, tokenin2, tokencomp2,tokentt2, hlogs2, trmnl2, lgs2, crnt2, ctbi2, cdnm2
                        
           
    if tyon > 2:
        if isinstance(trmnl2, list):
            trmnl = "&&".join(trmnl2)
            result = subprocess.run(trmnl ,shell=True, cwd=home, capture_output=True, text=True)
           
            daa = json.load(open("json/yolologs.json"))
            daa["stdout"].append(result.stdout)
            daa["stderr"].append(result.stderr)
            daa["returncode"].append(result.returncode)
           
            with open(yl1, "w", encoding="utf-8") as fes:
                json.dump(daa, fes, indent=4, ensure_ascii=False)
           
                for ame, cod, in zip(cdnm2, ctbi2, strict=True):
                    pathes = (home / ame).resolve()
                    if not pathes.is_relative_to(home):
                        raise ValueError("Invalid file path")
                       
                    pathes.parent.mkdir(parents=True, exist_ok=True)
                       
                       
                       
                    with open(pathes, "w", encoding="utf-8") as fff:
                               fff.write(cod.strip())
                               
                    with open(yolologsbake, "w", encoding="utf-8") as logses:
                                           json.dump(ldser, logses, indent=4)
                                
                return rspnse2, tokenin2, tokencomp2,tokentt2, hlogs2, trmnl2, lgs2, crnt2, ctbi2, cdnm2
    return rspnse2, tokenin2, tokencomp2,tokentt2, hlogs2, trmnl2, lgs2, crnt2, ctbi2, cdnm2

                    
def trueagent(prompt, images, dbname, dkname = None):
    context = cntxmnger(dbname)
    home = os.path.expanduser("~")
    violin = json.load(open("json/orchestration.json"))
    model = json.load(open("json/model.json"))
    mdl1 = model["m1"]
    mdl2 = model["m2"]
    mdl3 = model["m3"]

    rtrt = ""
    if images is not None:
        rtrt= sendimahes(images)

    prmpt = f"{prompt} {rtrt} always response in a json string with template from {violin} with a context of {context} "
    response = client.chat.send(
            model= prfmodel,
            messages=[{"role": "user", "content": prmpt}],
            max_tokens= tokebnsss
        )
    ser = response.choices[0].message.content

    dt = json.loads(ser)
    rspns1 = dt["rspnse"]
    plan = dt["plan"]
    chema = dt["chema"]
    docs = dt["docs"]
    dcprompt = dt['docsprompt']

    if docs is not None:
        pdf(docs, dcprompt, dkname)




    tokenn = response.usage.prompt_tokens
    tokenomp = response.usage.completion_tokens
    tokent = response.usage.total_tokens

    ret = {
    "stdout": [],
    "stderr": [],
    "returncode": [],
    "rtrncode": [],
    "stdin": []
    }


    yolologs1 = dbsession("json/00001.json")
    yl1 = yolologs1
    yolologs2 = dbsession("json/0000000001.json")
    yl2 = yolologs2
    yolologsmain = dbsession("json/000000000001.json")
    ylm = yolologsmain
    yolologsbake = dbsession("json/001.json")
    yolologs3 = dbsession("json/000000001.json")
    yl3= yolologs3
    search = dt["websearch"]

  


    with open(yl1, "w", encoding="utf-8") as fih1:
        json.dump(ret, fih1, indent=4)

    with open( yl2, "w", encoding="utf-8") as fih2:
            json.dump(ret, fih2, indent=4)

    with open(ylm, "w", encoding="utf-8") as fih3:
            json.dump(ret, fih3, indent=4)

    with open(yl3, "w", encoding="utf-8") as fih4:
            json.dump(ret, fih4, indent=4)

    jb1 = dt["job1"]
    jb2 = dt["job2"]
    trmnll = dt["library"]


    rspnse1 = rspnse2 = rspnse3 = ""
    tokenin1 = tokencomp1 = tokentt1 = 0
    tokenin2 = tokencomp2 = tokentt2 = 0
    tokenin3 = tokencomp3 = tokentt3 = 0
    hlogs1 = hlogs3 = hlogs2 = ""
    trmnl1 = trmnl2 = trmnl3 =""
    lgs1 = lgs2 = lgs3 = ""
    ctbi1 = ctbi2 = ctbi3 = []
    cdnm1= cdnm2=cdnm3 = []
    answer=""

    if trmnll is not None:
    
        rspnse1, tokenin1, tokencomp1, tokentt1 = yolo1(trmnll)
    if jb1 is not None:

        rspnse2, tokenin2, tokencomp2, tokentt2 = yolo2(jb1)

    if jb2 is not None:
        rspnse3, tokenin3, tokencomp3, tokentt3 = yolo3(jb2)

    if search is not None:
        answer = ask_with_search(search)
    
    prmpt2 = f"{rspnse2}(worker 2){rspnse3}(terminal){rspnse1}(worker 2) {hlogs1}{trmnl1}{lgs1}{ctbi1}{cdnm1} from worker one, {hlogs2}{trmnl2}{lgs2}{ctbi2}{cdnm2} from worker 2 {hlogs2}{trmnl2}{lgs2} from terminal, {answer} web search if not null"

    ronse = client.chat.send(
            model= prfmodel,
            messages=[{"role": "user", "content": prmpt2}],
            max_tokens= tokebnsss
        )


    tokenansin = ronse.usage.prompt_tokens
    tokenanscomp = ronse.usage.completion_tokens
    tokenanstot = ronse.usage.total_tokens

    tokenin = tokenin1 + tokenin2 + tokenin3 + tokenansin
    tokencomp = tokencomp1 + tokencomp2 + tokencomp3 + tokenanscomp
    tokentt = tokentt1 + tokentt2 + tokentt3 + tokenanstot
        
    rspns = ronse.choices[0].message.content



    return rspns, tokenin, tokencomp, tokentt


def cntxmnger(dbname):
    from uses import sessopmcontextmanager
    ffgf = sessopmcontextmanager(dbname)
    prmpt = f"Make a detailed story of what this people wanna do {ffgf} return in a string"

    response = client.chat.send(
            model= prfmodel,
            messages=[{"role": "user", "content": prmpt}],
            max_tokens= tokebnsss
        )

    ser = response.choices[0].message.content

    return ser



def encode_pdf(path):
    with open(path, "rb") as f:
        return f"data:application/pdf;base64,{base64.b64encode(f.read()).decode()}"

def pdf(path, prmptt, dkname):
    response = requests.post(urllllll,
    headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json"
    },
    json={
        "model": pdfmodel,
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": prmptt},
                {
                    "type": "file",
                    "file": {
                        "filename": dkname,
                        "file_data": encode_pdf(path)
                    }
                }
            ]
        }],
        "plugins": [{"id": "file-parser", "pdf": {"engine": "mistral-ocr"}}]
    }
    )


    answer = response.json()["choices"][0]["message"]["content"]
    tokenin = response.json()["usage"]["prompt_tokens"]
    tokencomp = response.json()["usage"]["completion_tokens"]
    tokentt = response.json()["usage"]["total_tokens"]

    return answer, tokenin, tokencomp, tokentt