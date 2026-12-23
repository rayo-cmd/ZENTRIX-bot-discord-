import discord
from discord import app_commands
import random

TOKEN = "SEU_TOKEN_AQUI"

intents = discord.Intents.default()

bot = discord.Client(intents=intents)
tree = app_commands.CommandTree(bot)


@bot.event
async def on_ready():
    await tree.sync()
    print(f"ZYTHER conectado como {bot.user}")


@tree.command(name="zyther", description="Conheca o ZYTHER")
async def zyther(interaction: discord.Interaction):
    embed = discord.Embed(
        title="⚡ ZYTHER | Beyond the Ordinary",
        description=(
            "Uma inteligencia digital criada para "
            "transformar sua experiencia no Discord.\n\n"
            "Sistemas inteligentes. Evolucao. Interacao."
        ),
        color=discord.Color.purple()
    )

    embed.add_field(
        name="Status",
        value="Online",
        inline=True
    )

    embed.add_field(
        name="Versao",
        value="1.0",
        inline=True
    )

    await interaction.response.send_message(embed=embed)


@tree.command(name="ping", description="Ver latencia do ZYTHER")
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)

    await interaction.response.send_message(
        f"⚡ ZYTHER online! Latencia: {latency}ms"
    )


@tree.command(name="missao", description="Receba uma missao aleatoria")
async def missao(interaction: discord.Interaction):
    missions = [
        "Conheca alguem novo no servidor.",
        "Ajude um membro da comunidade.",
        "Participe de uma conversa interessante.",
        "Compartilhe algo criativo.",
        "Descubra um canal novo."
    ]

    mission = random.choice(missions)

    embed = discord.Embed(
        title="🎯 Missao ZYTHER",
        description=mission,
        color=discord.Color.purple()
    )

    await interaction.response.send_message(embed=embed)


if not TOKEN or TOKEN == "SEU_TOKEN_AQUI":
    raise RuntimeError("Configure seu token do Discord!")

bot.run(TOKEN)
