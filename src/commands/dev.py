import aiohttp
import discord
from discord.ext import commands
from dotenv import dotenv_values
from src.__main__ import Bot

env = dotenv_values(".env")


class Developer(commands.Cog):
    def __init__(self, bot: Bot, api: str):
        self.bot = bot
        # Garante que não sobre barra duplicada e aponta para a rota da API
        self.api = f"{api.rstrip('/')}/api/images/upload"

    @commands.group(name="dev")
    @commands.is_owner()  # Garante que só você (dono do bot) pode usar
    async def dev(self, ctx: commands.Context):
        if ctx.invoked_subcommand is None:
            await ctx.reply("Use: `dev upload` anexando uma imagem.")

    @dev.command(name="upload")
    async def cmd_dev(self, ctx: commands.Context, name: str=None):
        if not ctx.message.attachments:
            await ctx.reply("Tá sem anexo.")
            return

        async with aiohttp.ClientSession() as session:
            for anexo in ctx.message.attachments:
                if name:
                    filename = name
                else:
                    filename = anexo.filename
                payload = {
                    "image": anexo.url,
                    "filename": name,
                }

                async with session.post(self.api, json=payload) as resp:
                    # Evita crash caso o Next.js retorne uma página HTML de erro (404/500)
                    if resp.content_type != "application/json":
                        texto = await resp.text()
                        await ctx.reply(f"A API não retornou JSON (Status {resp.status}). Verifique a rota `{self.api}`.")
                        print(texto[:300])
                        return

                    data = await resp.json()

                    if resp.status == 200 and data.get("success"):
                        link = data["url"]
                        await ctx.reply(f"Imagem salva com sucesso!\nLink: {link}")
                    else:
                        err = data.get("error", "Erro desconhecido")  # Removido o 'await' aqui
                        await ctx.reply(f"Erro ao enviar para a API ({resp.status}): {err}")


def setup(bot: Bot):
    bot.add_cog(Developer(bot, api=env["APIURL"]))