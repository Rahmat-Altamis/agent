import discord
import uses
import json
from discord.ext import commands
from discord import app_commands
from uses import sesssions
from uses import clear
from uses import changeprofider
from uses import piano
with open("json/key.json", "r") as key:
    dta = json.load(key)

did = dta["dcid"]
dckey = dta["dctoken"]
dbname = "1.db"
dbtk = "000001.db"
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="?",
    intents=intents
)
#    @bot.command()
#    async def hstr(ctx, limit: int =10):
#        if not ctx.channel.permissions_for(ctx.guild.me).read_message_history:


@bot.tree.command(name="ping", description="ping the bot")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("PING!")
@bot.event
async def tagged(message):
    if message.author.bot:
        return
    if bot.user in message.mentions:
        cntn = message.content.replace(f"<@{bot.user.id}>", "").replace(f"<@!{bot.user.id}>", "").strip()

    rspnse = sesssions(cntn, dbname, dbtk)

    await message.reply(f"{rspnse}")

@bot.event
async def replied(message):
    if message.author.bot:
        return
    if message.reference:
        rm = await message.channel.fetch_message(
            message.referance.message.id
        )
        if rm.author.id == bot.user.id:
            cntn = message.content

            rspnse = sesssions(cntn, dbname, dbtk)

            await message.reply(f"{rspnse}")

@bot.tree.command(name="clearmessage", description="for more faster and less context use")
async def clr(interaction: discord.interactions, password: int):
    usid = interaction.User.id

    pfguyfgeuf = 161803
    if usid is not did:
        await interaction.response.send_message("DUDE WHO Are YOU? you dont have authorize for this lol")
        await interaction.followup.send("if that real you set your id first via terminal (tutorial in readme)")
        return

    if usid is did:
        await interaction.response.send_message("u sure wants to clear this??? it cant be undone after it")
        await interaction.followup.send_message("use this command again and in password enter 161803 in password section")
        return

    if usid is did and password == pfguyfgeuf:
        ffp = clear(dbname, dbtk)
        await interaction.response.send_message(f"db {ffp} this is cant be undone")
        return

@bot.tree.command(name="changeprovideer", description="change your AI provider, dont put a thing if you only wants to change a few variable")
async def proviv (interaction: discord.interactions, token: str | None = None, urllls : str | None = None , modelll: str | None = None):
    usid= interaction.User.id

    if usid is not did:
        f = "MATE you are not authorized to do that"
        await interaction.followup.send_message(f"{f}")
        return
    

    bruuhuhuhu = changeprofider(urllls, token, modelll)    
    await interaction.response.send_message(f"variable changed for {urllls} token and {modelll}, with response of {bruuhuhuhu}")
    return

@bot.tree.command(name="agentorchestra", description="change the model in orchestration")
async def fegfufh (interaction: discord.interactions, m1=str, m2=str, m3=str):
    usid= interaction.user.id

    if usid is not did:
        f="mate you dont have any authorize to change things in here"
        await interaction.response.send_message(f"{f}")

    p= piano(m1, m2, m3)
    
    await interaction.response.send_message(f"model sett for m1 m2 and m3 in orchestration{p}")



    
    

