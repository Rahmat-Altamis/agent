#tryingplatform
import json
from openrouter import OpenRouter

client = OpenRouter(
    api_key="sk-hc-v1-",
    server_url="https://ai.hackclub.com/proxy/v1",
)

with open("prompt.json", "r") as file:
    data = json.load(file)

prompt = f"in {data} form make an apps that could download youtube video via yt dlp, ALWAYS RESPONSE IN THE DESIGNATED JSON FORM AND NO TEXT OUTSIDE THE JSON"

response = client.chat.send(
    model="moonshotai/kimi-k3.2-flash",
    messages=[
        {"role": "user", "content": prompt}
    ],
)

da = response.choices[0].message.content

with open("output.json", "w", encoding="utf-8") as fle:
  json.dump(da, fle, indent=4)

print(response.choices[0].message.content)