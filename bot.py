import discord
from discord import app_commands
from dotenv import load_dotenv
import os

load_dotenv()

bot = discord.Client(intents=discord.Intents.default())
tree= app_commands.CommandTree(bot)

class teamsmodal2(discord.ui.Modal, title="Teams"):
    red=discord.ui.TextDisplay("### <:crimsonrubysword:1578073787759460595> Red Team")
    redplayers = discord.ui.Label(
        text="Select players",
        component=discord.ui.UserSelect(
            placeholder="Select here...",
            min_values=1,
            max_values=20,
            required=True
        ),
    )
    blue=discord.ui.TextDisplay("### <:skybluesword:1578073790187966474> Blue Team")
    blueplayers = discord.ui.Label(
            text="Select players",
            component=discord.ui.UserSelect(
                placeholder="Select here...",
                min_values=1,
                max_values=20,
                required=True
            ),
        )
    
    async def on_submit(self, interaction: discord.Interaction):
        players2= self.redplayers.component.values
        players3= self.blueplayers.component.values
        bots=False

        for player in players2:
            if player.bot == True:
                bots=True
                break

        for player in players3:
            if player.bot == True:
                bots=True
                break

        if bots==True:
            class containererror(discord.ui.LayoutView):    
                container1 = discord.ui.Container(
                    discord.ui.TextDisplay(content="**Bots can't play**"),
                )
            await interaction.response.send_message(view=containererror())
        else:
            text1="**<:crimsonrubysword:1578073787759460595> Red Team**"
            for player in players2:
                text1 += f"\n> {player.name}"
            text1 += "\n\n**<:skybluesword:1578073790187966474> Blue Team**"
            for player in players3:
                text1 += f"\n> {player.name}"

            class containerconfirm(discord.ui.LayoutView):    
                container1 = discord.ui.Container(
                    discord.ui.TextDisplay(content="## Confirm teams"),
                    discord.ui.TextDisplay(content=text1),
                    discord.ui.Separator(visible=False, spacing=discord.SeparatorSpacing.small),
                    discord.ui.ActionRow(
                            discord.ui.Button(
                                style=discord.ButtonStyle.primary,
                                label="Accept",
                                custom_id="e50232ae8e62442dd738017a01b4c030",
                            ),
                            discord.ui.Button(
                                style=discord.ButtonStyle.secondary,
                                label="Edit",
                                custom_id="2705f358b0d1447ead827021191d32da",
                            ),
                    ),
                )




        await interaction.response.send_message(view=containerconfirm())

class finalsetup(discord.ui.Modal, title="Final things"):
    questions = discord.ui.Label(
        text="How many questions?",
        component=discord.ui.Select(
            placeholder="Select here...",
            min_values=1,
            max_values=1,
            required=True,
            options=[discord.SelectOption(label="3 questions",value="3"), discord.SelectOption(label="4 questions",value="4"), discord.SelectOption(label="5 questions", value="5"), discord.SelectOption(label="6 questions", value="6"), discord.SelectOption(label="7 questions", value="7"), discord.SelectOption(label="8 questions", value="8"), discord.SelectOption(label="9 questions", value="9"), discord.SelectOption(label="10 questions", value="10")]
        ),
    )
    rounds= discord.ui.Label(
        text="How many rounds?",
        component=discord.ui.Select(
            placeholder="Select here...",
            min_values=1,
            max_values=1,
            required=True,
            options=[discord.SelectOption(label="1 round", value="1"), discord.SelectOption(label="2 rounds", value="2"), discord.SelectOption(label="3 rounds", value="3"), discord.SelectOption(label="4 rounds", value="4"), discord.SelectOption(label="5 rounds", value="5")]
        )
    )
    
    async def on_submit(self, interaction: discord.Interaction):
        #i will do this tomorrow xd


        await interaction.response.send_message("")

class triviacontainer(discord.ui.LayoutView):    
    def __init__(self, number, question, option1, option2, option3, option4, color, disabled):
        super().__init__(accent_colour=color)
        container1 = discord.ui.Container(
            discord.ui.TextDisplay(content=f"-# {number}"),
            discord.ui.TextDisplay(content=f"**{question}**"),
            discord.ui.ActionRow(
                    discord.ui.Button(
                        style=discord.ButtonStyle.secondary,
                        label=f"{option1}",
                        custom_id=f"trivia-button-option-1-{option1}",
                        disabled=disabled
                    ),
                    discord.ui.Button(
                        style=discord.ButtonStyle.secondary,
                        label=f"{option2}",
                        custom_id=f"trivia-button-option-2-{option2}",
                        disabled=disabled
                    ),
            ),
            discord.ui.ActionRow(
                    discord.ui.Button(
                        style=discord.ButtonStyle.secondary,
                        label=f"{option3}",
                        custom_id=f"trivia-button-option-3-{option3}",
                        disabled=disabled
                    ),
                    discord.ui.Button(
                        style=discord.ButtonStyle.secondary,
                        label=f"{option4}",
                        custom_id=f"trivia-button-option-4-{option4}",
                        disabled=disabled
                    ),
            ),
        )
        self.add_item(container1)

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
    if option.value == "teams":
        await interaction.response.send_modal(teamsmodal2())
    if option.value == "singleplayer":
        await interaction.response.send_message()
    #await interaction.response.send_message(f"")

@bot.event
async def on_interaction(interaction: discord.Interaction):
    if interaction.type == discord.InteractionType.component:
        custom_id = interaction.data["custom_id"]

bot.run(os.environ.get("TOKEN"))