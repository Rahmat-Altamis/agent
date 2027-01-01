from openrouter import OpenRouter
import requests
import os
import json
from openai import OpenAI

servicekey = json.load(open("json/key.json"))
provdier = servicekey["provider"]
urllllll = servicekey["url"]
key = servicekey["hcai"]

def profkeycheck(key):
    ltt = "".join([c for c in key if c.isalpha()])[:4]

    if ltt == "sk-h":
        return "openrouter"

    if ltt == "LLM_":
        return "meta"


def provider():
    if provdier == "meta":
        return OpenAI(api_key=key, base_url=urllllll)
    elif provdier == "openrouter":
        return OpenRouter(api_key=key, base_url=urllllll)

    else:
        return "provider is not valid you could change it in key.json(currently only meta and openrouter (hackclub ai is openrouter))"

    

    
