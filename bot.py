import discord
from discord import app_commands
from dotenv import load_dotenv
import os

load_dotenv()

bot = discord.Client(intents=discord.Intents.default())
tree= app_commands.CommandTree(bot)

@bot.event
async def on_ready():
    print(f"bot ready")
    await tree.sync()

@tree.command(name = "play", description = "start a new game")
@app_commands.describe(option="Gamemode")
@app_commands.choices(option=[
    app_commands.Choice(name="Singleplayer", value="singleplayer"),
    app_commands.Choice(name="Teams", value="teams"),
    app_commands.Choice(name="Everyone", value="everyone"),
])
async def play(interaction, option: app_commands.Choice[str]):
    await interaction.response.send_message(f"test")

bot.run(os.environ.get("TOKEN"))