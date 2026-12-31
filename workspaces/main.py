import os

import discord


def create_client():
    intents = discord.Intents.default()
    client = discord.Client(intents=intents)

    @client.event
    async def on_ready():
        print(f'Logged in as {client.user}')

    return client


if __name__ == '__main__':
    token = os.environ.get('DISCORD_TOKEN')
    if not token:
        raise SystemExit('Set the DISCORD_TOKEN environment variable before running the bot.')

    create_client().run(token)