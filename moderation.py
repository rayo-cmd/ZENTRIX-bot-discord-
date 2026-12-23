
import discord
from discord import app_commands


def setup_moderation(tree):

    @tree.command(
        name="limpar",
        description="Limpa mensagens de um canal"
    )
    @app_commands.describe(
        quantidade="Quantidade de mensagens para apagar (1-50)"
    )
    @app_commands.checks.has_permissions(
        manage_messages=True
    )
    async def limpar(
        interaction: discord.Interaction,
        quantidade: app_commands.Range[int, 1, 50]
    ):
        await interaction.response.defer(ephemeral=True)

        deleted = await interaction.channel.purge(
            limit=quantidade
        )

        await interaction.followup.send(
            f"🧹 {len(deleted)} mensagens removidas.",
            ephemeral=True
        )


    @limpar.error
    async def limpar_error(interaction, error):
        if isinstance(
            error,
            app_commands.MissingPermissions
        ):
            message = "Você precisa da permissão Gerenciar Mensagens."
        else:
            message = "Ocorreu um erro ao executar o comando."

        if interaction.response.is_done():
            await interaction.followup.send(
                message,
                ephemeral=True
            )
        else:
            await interaction.response.send_message(
                message,
                ephemeral=True
            )
