from discord.ext import commands
from src.__main__ import Bot
import discord
import requests
from dotenv import dotenv_values
import random
import json
from datetime import datetime, timedelta
import asyncio
import os
env = dotenv_values(".env")


class Yen(commands.Cog):
    def __init__(self, bot: Bot):
        self.bot = bot
        self.api =  os.getenv("APIURL") or env.get("APIURL")

    @commands.group(name="yen")
    async def yen(self, ctx: commands.Context):
        pass

    @yen.command(name="help", aliases=["h", "ajuda", "ayuda", "info", "informação", "informacao", "information", "información"])
    async def cmd_info(self, ctx: commands.Context):
        embed = discord.Embed(title="Yu Gi Oh Unofficial Command", description="A Yu-Gi-Oh! command using an API called YGOPRODeck", color=0xff00ff)
        
        await ctx.reply(embeds=[embed])
    @yen.command(name="daily")
    async def cmd_daily(self, ctx: commands.Context):
        now = datetime.now()
        user_id = str(ctx.author.id)
        yen_bonus = 0

        with requests.Session() as session:
            body = {"userId": user_id, "yen": 0}
            response = session.post(f"{self.api}/api/ygo/users/get", json=body)

            if response.status_code == 200:
                yen_bonus = 1000
            elif response.status_code == 403:
                yen_bonus = 0
            else:
                yen_bonus = -1

            if yen_bonus < 0:
                await ctx.reply("Eita, deu um erro muito esquisito aqui. Eu acho que foi na parte da API, pior que não sei o que é isso.")
                return

            try:
                formated = response.json()
            except ValueError:
                formated = json.loads(response.content)

            daily_yen_base = random.randint(0, 5000)
            can_daily = False
            daily = None
            cooldown = timedelta(hours=24)

            daily_raw = formated.get("data", {}).get("daily")
            if not daily_raw:
                can_daily = True
            else:
                try:
                    daily = datetime.fromisoformat(daily_raw)
                    if (now - daily) >= cooldown:
                        can_daily = True
                    else:
                        can_daily = False
                except (TypeError, ValueError):
                    # Se vier fora do formato ISO esperado, trata como inválido/sem data válida
                    can_daily = False

            if can_daily:
                total_yen = yen_bonus + daily_yen_base
                iso_now = now.isoformat()
                update_body = {
                    "userId": user_id,
                    "yen": total_yen,
                    "daily": iso_now,
                }
                update_response = session.post(f"{self.api}/api/ygo/users/update", json=update_body)

                if update_response.status_code == 200:
                    embed = discord.Embed(
                        title=f"{total_yen} yens",
                        description=(
                            f"🥰 Pensão de cada dia da titia Becca resgatada. E foi no valor de {total_yen} yens.\n\n"
                            f"💸 Aliás, caso você queira mais, você pode votar no top.gg; o link vai estar embaixo quando estiver disponível. Vote são limitados a 1 a cada 12 horas. Isso que diz 2 por dia e você rende 5k de yen\n\n"
                            f"💻 Uma outra dica é você assistir ao anúncio para pagar minhas host e me ajudar também. Cada anúncio são 2k de yen, já te garante um deck no Yuji Oh ou Pokémon TCG. Os anúncios são limitados a 3 por dia."
                        ),
                        color=0x00FF00,
                    )
                    embed.set_image(url="https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/dailyyen")
                    await ctx.reply(embed=embed)
                else:
                    await ctx.reply("Ops, eu acho que a API não está funcionando, porém ninguém não me contou o que é uma API.")
            else:
                remaining = cooldown - (now - daily)
                total_seconds = max(0, int(remaining.total_seconds()))
                hour, remainder = divmod(total_seconds, 3600)
                minute, sec = divmod(remainder, 60)

                parts = []
                if hour > 0:
                    parts.append(f"Horas: {hour}")
                if minute > 0:
                    parts.append(f"Minutos: {minute}")
                if sec > 0:
                    parts.append(f"Segundos: {sec}")

                msg = "\n".join(parts) if parts else "Menos de 1 segundo"
                embed = discord.Embed(
                    title="Não tem daily para hoje, você sabe disso.",
                    description=f"Eu sei que é clichê, e tem em todos os bots, mas preciso colocar mais, faltam exatos.\n{msg}",
                    color=0xFF0000,
                )
                await ctx.reply(embed=embed)
    @yen.command(name="atm")
    async def cmd_atm(self, ctx: commands.Context, user: discord.User = None):
        with requests.Session() as session:
            author = ctx.author
            if user:
                author = user
            body = {"userId": str(author.id)}
            response = session.post(self.api+"/api/ygo/users/get", json=body)
            formated = json.loads(response.content)
            if formated.get("data", {}).get("yen"):
                yen = formated["data"]["yen"]
            else:
                yen = 0

            msg = [
                "Parece a economia do Brasil.",  # 0: yen == 0
                "Eh, tá meio ruim.",  # 1: 0 < yen < 1000
                "Está encaminhada de probreza para a classe média.",  # 2: 1000 <= yen < 2000
                "Mensagem caiu em um limbo, já que meu programador é preguiçoso e não fez uma mensagem para isso, e também era às 4:10 da manhã.\nDito isso por favor paga meu buy coffe sou pobre",  # 3: 2000 <= yen < 10000
                "Já pode brincar um pouco.",  # 4: 10000 <= yen < 50000
                "Ei, você está extraviando dinheiro?",  # 5: 50000 <= yen < 100000
                "Esse é o efeito de ver muitos anúncios para ajudar a beca e também votar. Esqueci ksksks.",  # 6: 100000 <= yen < 1000000
                "Se não me engano, esse dinheiro, no máximo, no GTA San Andreas, porém aqui não tem limite, então continua.Se não me engano, esse dinheiro, no máximo, no GTA San Andreas, porém aqui não tem limite, então continua. É uma coisa: essa frase foi escrita ouvindo a música do GTA SA do Markin. Ainda sou raiz.",  # 7: yen >= 1000000
            ]

            if yen <= 0:
                choice = msg[0]
            elif yen < 1000:
                choice = msg[1]
            elif yen < 2000:
                choice = msg[2]
            elif yen < 10000:
                choice = msg[3]
            elif yen < 50000:
                choice = msg[4]
            elif yen < 100000:
                choice = msg[5]
            elif yen < 1000000:
                choice = msg[6]
            else:
                choice = msg[7]
            embed = discord.Embed(title=f"Tem **{yen} yens**",description=f'\nAqui uma mensagem carinhosa de nossa querida bot.\n||{choice}||', colour=0x00ff00)
            if author == ctx.author.id:
                embed = discord.Embed(description=f'Você possui {yen} yens\n', colour=0x00ff00)
            embed.set_thumbnail(url=author.avatar.url)
            embed.set_footer(icon_url=ctx.bot.user.avatar.url, text="Dicas da beca: essa página de ATM pode ser totalmente customizada.\nAliás, essa imagem é do Wikipedia.")
            embed.set_image(url="https://upload.wikimedia.org/wikipedia/commons/7/76/P103-2000Yen-%282000%29_front.jpg?utm_source=pt.wikipedia.org&utm_campaign=index&utm_content=thumbnail_unscaled")
            await ctx.reply(embed=embed)



def setup(bot: Bot):
    bot.add_cog(Yen(bot=bot, ))