
import discord
from discord import app_commands
import os

from database import initialize, get_xp, add_xp, get_level
from leaderboard import format_leaderboard
from achievements import get_achievements
from moderation import setup_moderation
from logger import info

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = discord.Client(intents=intents)
tree = app_commands.CommandTree(bot)

initialize()
setup_moderation(tree)


@bot.event
async def on_ready():
    await tree.sync()
    info(f"ZYTHER conectado como {bot.user}")


@bot.event
async def on_message(message):
    if message.author.bot:
        return

    add_xp(message.author.id, 5)


@tree.command(name="zyther", description="Conheca o ZYTHER")
async def zyther(interaction):
    await interaction.response.send_message(
        "⚡ **ZYTHER** | Beyond the Ordinary.\n"
        "Uma nova inteligencia digital para Discord."
    )


@tree.command(name="perfil", description="Veja seu perfil")
async def perfil(interaction):
    xp = get_xp(interaction.user.id)
    level = get_level(interaction.user.id)

    await interaction.response.send_message(
        f"👤 {interaction.user.mention}\n"
        f"⭐ Nivel: {level}\n"
        f"⚡ XP: {xp}"
    )


@tree.command(name="ranking", description="Veja o ranking")
async def ranking(interaction):
    await interaction.response.send_message(
        format_leaderboard()
    )


@tree.command(name="conquistas", description="Veja suas conquistas")
async def conquistas(interaction):
    xp = get_xp(interaction.user.id)
    achievements = get_achievements(xp)

    if not achievements:
        text = "Ainda nao desbloqueou conquistas."
    else:
        text = "\n".join(
            f"{a['emoji']} **{a['name']}**"
            for a in achievements
        )

    await interaction.response.send_message(text)


if not TOKEN:
    raise RuntimeError("Configure DISCORD_TOKEN!")

bot.run(TOKEN)
