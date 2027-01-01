from openrouter import OpenRouter
import requests
import os
import json
from openai import OpenAI

servicekey = json.load(open("json/key.json"))
provdier = servicekey["provider"]
urllllll = servicekey["url"]
key = servicekey["hcai"]
prfmodel = servicekey["prfmodel"]
tokebness = servicekey["tokens"]

def provkeycheck():
    ltt = "".join([c for c in key if c.isalpha()])[:4]
    ggh = "".join([c for c in key if c.isalpha()])[:3]

    if ltt == "sk-h":
        return "hcai"

    if ltt == "LLM_":
        return "meta"

    if ltt == "sk-or":
        return "openrouter"

    if ggh == "fw_":
        return "fireworks"

    else:
        return "provider cant be identified"


def provider():
    if provider == "meta":
        return OpenAI(api_key=key, base_url=urllllll)
    elif provider == "openrouter" == "hcai":
        return OpenRouter(api_key=key, base_url=urllllll)
    elif provider == "fireworks":
        return OpenAI(api_key=key,base_url= urllllll)
    else:
        return "provider is not valid you could change it in key.json(currently only meta and openrouter (hackclub ai is openrouter based btw))"

def chat(prompt, modelllm, prfmodelll):
    response = modelllm.chat.send(
        model= prfmodelll,
        messages=[{"role": "user", "content": prompt}],
        max_tokens= tokebness
    )

    return response
    

    
