from src.__main__ import Bot
import discord
from discord.ext import commands
import aiohttp

class Tcg(commands.Cog):
    def __init__(self, bot: Bot, api: str):
        self.api = api
    async def run_store(self, ctx: commands.Context | discord.ApplicationContext):
        async with aiohttp.ClientSession() as session:

            embed = discord.Embed(title="Loja de cartas e itens TCG.", description="Selecione o tipo de loja abaixo. E gaste todo seu dinheiro.")
            embed.set_thumbnail(url=ctx.author.display_avatar.url)
            embed.set_footer(text="Dica da beca: caso falte yen, você consegue ganhar mais com o yen diário. Além disso, você consegue uma segunda carga de daily dando vote na nossa bot, e mais temos também a opção de ver anúncio em troca de uma boa quantidade de yen (lembrando isso não é obrigatório e isso conta como uma ajuda ao meu dev e minhas hospedagens). Obrigado pela atenção.", icon_url=ctx.bot.user.display_avatar.url)
            await ctx.reply(embed=embed)
    async def run_buy_store(self, ctx: commands.Context | discord.ApplicationContext):
        pass