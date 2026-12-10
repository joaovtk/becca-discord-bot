from discord.ext import commands
from src.__main__ import Bot
import discord
import requests
from dotenv import dotenv_values
import random
import json
from datetime import datetime
import asyncio

env = dotenv_values(".env")


class Yen(commands.Cog):
    def __init__(self, bot: Bot, api: str):
        self.bot = bot
        self.api = env["APIURL"]

    @commands.group(name="yen")
    async def yen(self, ctx: commands.Context):
        pass

    @yen.command(name="help", aliases=["h", "ajuda", "ayuda", "info", "informação", "informacao", "information", "información"])
    async def cmd_info(self, ctx: commands.Context):
        embed = discord.Embed(title="Yu Gi Oh Unofficial Command", description="A Yu-Gi-Oh! command using an API called YGOPRODeck", color=0xff00ff)
        
        await ctx.reply(embeds=[embed])

    @yen.command(name="daily")
    async def cmd_daily(self, ctx: commands.Context):
        now = datetime.today()
        yen_bonus = 0
        print(self.api)
        with requests.Session() as session:
            body = {"userId": ctx.author.id, "yen": 0}
            response = session.post(self.api+"/api/ygo/users/get", json=body)
            if response.status_code == 200:
                yen_bonus = 1000

            elif response.status_code == 403:
                yen_bonus = 0
            else:
                yen_bonus = -1
            print(response.status_code)
            print(body)
        if yen_bonus < 0:
            await ctx.reply("Eita, deu um erro muito esquisito aqui. Eu acho que foi na parte da API, pior que não sei o que é isso.")
        else:
            daily_yen = random.randint(0, 5000) 
        formated = json.loads(response.content)
            
        can_daily = False
        daily_cond = formated.get("data", {}).get("daily") 
        print(str(formated["data"]["userId"]))
        if not daily_cond:
            print("True")
            can_daily = True
        else:
            print("False")
            # Adicionanr logica para recusar datas nao formatadas
            daily = datetime.fromisoformat(formated["data"]["daily"])
            # Caso da erro inverter minha cabeca ta lenta
            if now.hour < daily.hour:
                can_daily = True

            else:
                can_daily = False
        if can_daily:
            def check(message: discord.Message):
                return message.author.id == ctx.author.id and not message.author.bot
            response = session.post(self.api+"/api/ygo/users/get", json=body)
            daily_yen = yen_bonus + daily_yen
            iso_now = datetime.isoformat(now)
            update_body = {"userId": str(ctx.author.id), "yen": daily_yen, "daily": iso_now}
            update_response = session.post(self.api+"/api/ygo/users/update", json=update_body)
            if update_response.status_code == 200:
                embed = discord.Embed(title=f"{daily_yen} yens", description=f"🥰 Pensão de cada dia da titia Becca resgatada. E foi no valor de {daily_yen} yens.\n\n💸 Aliás, caso você queira mais, você pode votar no top.gg; o link vai estar embaixo quando estiver disponível. Vote são limitados a 1 a cada 12 horas. Isso que diz 2 por dia e você rende 5k de yen \n\n💻 Uma outra dica é você assistir ao anúncio para pagar minhas host e me ajudar também. Cada anúncio são 2k de yen, já te garante um deck no Yuji Oh ou Pokémon TCG. Os anúncios são limitados a 3 por dia.\n\n", color=0xff0000)
                embed.set_image(url="https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/dailyyen")
                await ctx.reply(embed=embed)
            else:
                await ctx.reply("Ops, eu acho que a API não está funcionando, porém ninguém não me contou o que é uma API.")
        else:
            await ctx.reply("Sem daily para voce negueba")
    @yen.command(name="atm")
    async def cmd_atm(self, ctx: commands.Context, user: discord.User = None):
        with requests.Session() as session:
            author = ctx.author.id
            if user:
                author = user.id
            body = {"userId": author}
            response = session.post(self.api+"/api/ygo/users/get", json=body)
            yen = response["data"]["yen"]
            msg = [
                "Uma potente caixa de som Knup RO822 5W RMS para você ouvir phonk.",
                "Dá para comprar uma Vandal ego em promoção no Valorant.",
                ""
            ]
            choice = ""

            if yen > 1000 and yen < 2000:
                choice = msg[0]
            elif yen > 
            embed = discord.Embed(description=f'Tem **{yen} yens**')
            if author == ctx.author.id:
                embed = discord.Embed(description=f'{yen} ')



def setup(bot: Bot):
    bot.add_cog(Yen(bot=bot, api=env["APIURL"]))