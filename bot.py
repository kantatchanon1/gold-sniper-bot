import discord
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print("BOT ONLINE")

    channel = client.get_channel(CHANNEL_ID)
    await channel.send("🚀 GOLD SNIPER BOT ONLINE")

client.run(TOKEN)
