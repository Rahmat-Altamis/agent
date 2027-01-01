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
    if key.startswith("sk-or-"):
        return"openrouter"
    elif key.startswith("LLM_"):
        return"meta"
    elif key.startswith("sk-hc-"):
        return "hcai"

    elif key.startswith("fw_"):
        return "fireworks"
    else:
        return"provider cant be identified yet its is not openrouter, hackclub ai or meta model from meta"

def provider():
    if provider == "meta":
        return OpenAI(api_key=key, base_url=urllllll)
    elif provider == "openrouter" == "hcai":
        return OpenRouter(api_key=key, base_url=urllllll)
    elif provider == "fireworks":
        return OpenAI(api_key=key,base_url= urllllll)
    else:
        return "provider is not valid you could change it in key.json(currently only meta and openrouter (hackclub ai is openrouter based btw)) also fireworks accepted"

def chat(prompt, modelllm, prfmodelll):

    if provider == "openrouter":
      response = modelllm.chat.send(
        model= prfmodelll,
        messages=[{"role": "user", "content": prompt}],
        max_tokens= tokebness
      )

      return response

    elif provider == "meta" or "fireworks":
        response = modelllm.chat.completions.create(
            model=prfmodel,
            messages=[{"role": "user", "content": prompt}],
            max_tokens= tokebness
        )
        return response
    
def aicalling(prompt, modelsss):
    servicekey = json.load(open("json/key.json"))
    provider = servicekey["provider"]
    if provider == "meta":
        modellm =  OpenAI(api_key=key, base_url=urllllll)
        response = modellm.chat.completions.create(
                    model=modelsss,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens= tokebness
                )
        return response

    if provider == "openrouter":
        modellm= OpenRouter(api_key=key, base_url=urllllll)
        response = modellm.chat.send(
                model= modelsss,
                messages=[{"role": "user", "content": prompt}],
                max_tokens= tokebness
              )
        return response
    
    if provider == "fireworks":
        modellm =  OpenAI(api_key=key, base_url=urllllll)
        response = modellm.chat.completions.create(
                    model=modelsss,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens= tokebness
                )
        return response

    if provider == "hcai":
        modellm =  OpenRouter(api_key=key, base_url=urllllll)
        response = modellm.chat.completions.create(
                    model=modelsss,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens= tokebness
                )
        return response