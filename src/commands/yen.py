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
import traceback
env = dotenv_values(".env")

import asyncio
import json
import random
from datetime import datetime, timedelta
import traceback
import aiohttp
import discord
from discord.ext import commands


class YenCog(commands.Cog):
    def __init__(self, bot: discord.Bot, api: str):
        self.bot = bot
        self.api = api

    # -----------------------------
    # Lógica compartilhada (prefix + slash)
    # -----------------------------
    async def _run_help(self, ctx_or_inter):
        embed = discord.Embed(
            title="Yu Gi Oh Unofficial Command",
            description="A Yu-Gi-Oh! command using an API called YGOPRODeck",
            color=0xFF00FF,
        )
        if isinstance(ctx_or_inter, commands.Context):
            await ctx_or_inter.reply(embeds=[embed])
        else:
            await ctx_or_inter.respond(embeds=[embed])

    async def _run_daily(self, ctx_or_inter, author: discord.User | discord.Member):
        now = datetime.now()
        user_id = str(author.id)
        yen_bonus = 0

        async def send_msg(text=None, embed=None):
            if isinstance(ctx_or_inter, commands.Context):
                if embed:
                    await ctx_or_inter.reply(embed=embed)
                else:
                    await ctx_or_inter.reply(text)
            else:
                if embed:
                    await ctx_or_inter.respond(embed=embed)
                else:
                    await ctx_or_inter.respond(text)

        async with aiohttp.ClientSession() as session:
            body = {"userId": user_id, "yen": 0}
            async with session.post(f"{self.api}/api/ygo/users/get", json=body) as response:
                if response.status == 200:
                    yen_bonus = 1000
                elif response.status == 403:
                    yen_bonus = 0
                else:
                    yen_bonus = -1

                if yen_bonus < 0:
                    await send_msg("Eita, deu um erro muito esquisito aqui. Eu acho que foi na parte da API, pior que não sei o que é isso.")
                    return

                raw_text = await response.text()
                try:
                    formated = json.loads(raw_text)
                except ValueError:
                    await send_msg("Erro ao interpretar a resposta da API.")
                    return

            daily_yen_base = random.randint(0, 5000)
            can_daily = False
            daily = None
            cooldown = timedelta(hours=24)

            daily_raw = (formated.get("data") or {}).get("daily")
            if not daily_raw:
                can_daily = True
            else:
                try:
                    daily = datetime.fromisoformat(daily_raw)
                    can_daily = (now - daily) >= cooldown
                except (TypeError, ValueError):
                    can_daily = False

            if can_daily:
                total_yen = yen_bonus + daily_yen_base
                update_body = {
                    "userId": user_id,
                    "yen": total_yen,
                    "daily": now.isoformat(),
                }
                async with session.post(f"{self.api}/api/ygo/users/update", json=update_body) as update_response:
                    if update_response.status == 200:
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
                        await send_msg(embed=embed)
                    else:
                        await send_msg("Ops, eu acho que a API não está funcionando, porém ninguém não me contou o que é uma API.")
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
                await send_msg(embed=embed)

    async def _run_atm(self, ctx_or_inter, requester: discord.User | discord.Member, user: discord.User | None = None):
        target = user or requester

        async with aiohttp.ClientSession() as session:
            body = {"userId": str(target.id)}
            async with session.post(f"{self.api}/api/ygo/users/get", json=body) as response:
                formated = await response.json(content_type=None)

        yen = (formated.get("data") or {}).get("yen") or 0

        msg = [
            "Parece a economia do Brasil.",
            "Eh, tá meio ruim.",
            "Está encaminhada de probreza para a classe média.",
            "Mensagem caiu em um limbo, já que meu programador é preguiçoso e não fez uma mensagem para isso, e também era às 4:10 da manhã.\nDito isso por favor paga meu buy coffe sou pobre",
            "Já pode brincar um pouco.",
            "Ei, você está extraviando dinheiro?",
            "Esse é o efeito de ver muitos anúncios para ajudar a beca e também votar. Esqueci ksksks.",
            "Se não me engano, esse dinheiro, no máximo, no GTA San Andreas, porém aqui não tem limite, então continua.Se não me engano, esse dinheiro, no máximo, no GTA San Andreas, porém aqui não tem limite, então continua. É uma coisa: essa frase foi escrita ouvindo a música do GTA SA do Markin. Ainda sou raiz.",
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

        if target.id == requester.id:
            embed = discord.Embed(title=f"Você possui {yen} yens\n",description=f"\nAqui uma mensagem carinhosa de nossa querida bot.\n||{choice}||", colour=0x00FF00)
        else:
            embed = discord.Embed(
                title=f"Tem **{yen} yens**",
                description=f"\nAqui uma mensagem carinhosa de nossa querida bot.\n||{choice}||",
                colour=0x00FF00,
            )

        if target.display_avatar:
            embed.set_thumbnail(url=target.display_avatar.url)
        if self.bot.user and self.bot.user.display_avatar:
            embed.set_footer(
                icon_url=self.bot.user.display_avatar.url,
                text="Dicas da beca: essa página de ATM pode ser totalmente customizada.\nAliás, essa imagem é do Wikipedia.",
            )
        embed.set_image(
            url="https://upload.wikimedia.org/wikipedia/commons/7/76/P103-2000Yen-%282000%29_front.jpg?utm_source=pt.wikipedia.org&utm_campaign=index&utm_content=thumbnail_unscaled"
        )

        if isinstance(ctx_or_inter, commands.Context):
            await ctx_or_inter.reply(embed=embed)
        else:
            await ctx_or_inter.respond(embed=embed)

    async def _run_pay(
        self,
        ctx_or_inter,
        channel: discord.abc.Messageable,
        author: discord.User | discord.Member,
        user: discord.Member | discord.User | None,
        yen: str | None,
    ):
        if not user:
            raise commands.BadArgument("user")
        if user.id == author.id:
            raise commands.BadArgument("self_pay")
        if not yen:
            raise commands.BadArgument("yen")

        minimo = 1
        maximo = 1_000_000_000_000
        yen_limpo = yen.lower().strip().replace(",", ".")

        if yen_limpo.endswith("mil"):
            valor = float(yen_limpo.removesuffix("mil").strip()) * 1_000
        elif yen_limpo.endswith("k"):
            valor = float(yen_limpo.removesuffix("k").strip()) * 1_000
        elif yen_limpo.endswith("mi"):
            valor = float(yen_limpo.removesuffix("mi").strip()) * 1_000_000
        elif yen_limpo.endswith("mm"):
            valor = float(yen_limpo.removesuffix("mm").strip()) * 1_000_000
        elif yen_limpo.endswith("bi"):
            valor = float(yen_limpo.removesuffix("bi").strip()) * 1_000_000_000
        elif yen_limpo.endswith("b"):
            valor = float(yen_limpo.removesuffix("b").strip()) * 1_000_000_000
        else:
            valor = float(yen_limpo)

        valor = int(valor)
        if not (minimo <= valor <= maximo):
            raise commands.BadArgument("limite")

        prompt_text = (
            f"{user.mention}, {author.mention} quer te dar **{valor:,}** yen. "
            f"Ambos devem digitar `y` no chat para confirmar (qualquer outra mensagem cancela)."
        )

        if isinstance(ctx_or_inter, commands.Context):
            msg = await ctx_or_inter.reply(prompt_text)
        else:
            inter_msg = await ctx_or_inter.respond(prompt_text)
            msg = await inter_msg.original_response()

        pendentes = {author.id, user.id}

        def check(m: discord.Message):
            return m.channel == channel and m.author.id in pendentes

        while pendentes:
            resposta = await self.bot.wait_for("message", check=check, timeout=30.0)
            if resposta.content.lower().strip() == "y":
                await resposta.add_reaction("👍🏻")
                pendentes.remove(resposta.author.id)
            else:
                await resposta.add_reaction("👎🏻")
                await channel.send("Opa, opa, você cancelou, tá me fazendo de boba.")
                return

        async with aiohttp.ClientSession() as session:
            async with session.post(f"{self.api}/api/ygo/users/get", json={"userId": str(author.id)}) as r_auth:
                formated = await r_auth.json(content_type=None)

            saldo_author = (formated.get("data") or {}).get("yen", 0)
            if saldo_author < valor:
                raise commands.BadArgument("sem_saldo")

            async with session.post(f"{self.api}/api/ygo/users/get", json={"userId": str(user.id), "yen": 0}) as r_targ:
                formatedpaytarget = await r_targ.json(content_type=None)

            saldo_target = (formatedpaytarget.get("data") or {}).get("yen", 0)

            paybodyauthor = {"userId": str(author.id), "yen": saldo_author - valor}
            paybodytarget = {"userId": str(user.id), "yen": saldo_target + valor}

            async with session.post(f"{self.api}/api/ygo/users/update", json=paybodyauthor) as r_up_a:
                formatedauthor = await r_up_a.json(content_type=None)
            async with session.post(f"{self.api}/api/ygo/users/update", json=paybodytarget) as r_up_t:
                formatedtarget = await r_up_t.json(content_type=None)

            await msg.edit(
                content=f"Agora {author.mention} tem {formatedauthor['data']['yen']} yens, "
                        f"e o {user.mention} tem {formatedtarget['data']['yen']}."
            )

    # -----------------------------
    # Comandos de Prefixo (!yen ...)
    # -----------------------------
    @commands.group(name="yen", invoke_without_command=True)
    async def yen_prefix(self, ctx: commands.Context):
        await self._run_help(ctx)

    @yen_prefix.command(
        name="help",
        aliases=["h", "ajuda", "ayuda", "info", "informação", "informacao", "information", "información"],
    )
    async def cmd_info_prefix(self, ctx: commands.Context):
        await self._run_help(ctx)

    @yen_prefix.command(name="daily")
    async def cmd_daily_prefix(self, ctx: commands.Context):
        await self._run_daily(ctx, ctx.author)

    @yen_prefix.command(name="atm")
    async def cmd_atm_prefix(self, ctx: commands.Context, user: discord.User = None):
        await self._run_atm(ctx, ctx.author, user)

    @yen_prefix.command(name="pay")
    async def cmd_pay_prefix(self, ctx: commands.Context, user: discord.Member = None, yen: str = None):
        await self._run_pay(ctx, ctx.channel, ctx.author, user, yen)

    @cmd_pay_prefix.error
    async def pay_prefix_error(self, ctx: commands.Context, error: commands.CommandError):
        erro_real = getattr(error, "original", error)
        if isinstance(error, commands.MemberNotFound):
            await ctx.reply("💣 Essa pessoa não está nos meus arquivos; devo colocar um cartaz de desaparecido. Resumindo, não encontrei o ID.")
        elif isinstance(error, commands.BadArgument):
            motivo = str(error)
            if motivo == "user":
                await ctx.reply("💣 Ei, você vai pagar quem? Forneça o usuário logo, por favor, nem que seja o id.")
            elif motivo == "yen":
                await ctx.reply("💸 Só falta isso: você esqueceu o valor para pagar a cabeça, fritou fazendo contas. Forneça o valor que você quer pagar.")
            elif motivo == "self_pay":
                await ctx.reply("💸 Cabeção não transfira Yen para sim, mesmo aqui não virou Varzea ainda, não.")
            elif motivo == "limite":
                await ctx.reply("💣 Você chegou no valor máximo ou mínimo? Estou com preguiça de te avisar, seu burro.")
            elif motivo == "sem_saldo":
                await ctx.reply("💸 Você é pobre e não tem dinheiro.")
            else:
                await ctx.reply(f"💣 Argumento inválido: {motivo}")
        elif isinstance(erro_real, ValueError):
            await ctx.reply("💣 Digite um valor válido, por favor. Isso aí não é um número.")
        elif isinstance(erro_real, (asyncio.TimeoutError, TimeoutError)):
            await ctx.send("E o tempo acabou.")
        else:
            traceback.print_exception(type(erro_real), erro_real, erro_real.__traceback__)

    # -----------------------------
    # Slash Commands (/yen ...)
    # -----------------------------
    yen_slash = discord.SlashCommandGroup("yen", "Comandos de Yen do Yu-Gi-Oh!")

    @yen_slash.command(name="help", description="Mostra informações sobre o comando de Yen")
    async def cmd_info_slash(self, ctx: discord.ApplicationContext):
        await self._run_help(ctx)

    @yen_slash.command(name="daily", description="Resgata seu Yen diário")
    async def cmd_daily_slash(self, ctx: discord.ApplicationContext):
        await self._run_daily(ctx, ctx.user)

    @yen_slash.command(name="atm", description="Consulta o saldo de Yen seu ou de outro usuário")
    async def cmd_atm_slash(self, ctx: discord.ApplicationContext, user: discord.User = None):
        await self._run_atm(ctx, ctx.user, user)

    @yen_slash.command(name="pay", description="Transfere Yen para outro usuário")
    async def cmd_pay_slash(self, ctx: discord.ApplicationContext, user: discord.User, yen: str):
        try:
            await self._run_pay(ctx, ctx.channel, ctx.user, user, yen)
        except commands.BadArgument as e:
            motivo = str(e)
            if motivo == "user":
                await ctx.respond("💣 Ei, você vai pagar quem? Forneça o usuário logo, por favor, nem que seja o id.")
            elif motivo == "yen":
                await ctx.respond("💸 Só falta isso: você esqueceu o valor para pagar a cabeça, fritou fazendo contas. Forneça o valor que você quer pagar.")
            elif motivo == "self_pay":
                await ctx.respond("💸 Cabeção não transfira Yen para sim, mesmo aqui não virou Varzea ainda, não.")
            elif motivo == "limite":
                await ctx.respond("💣 Você chegou no valor máximo ou mínimo? Estou com preguiça de te avisar, seu burro.")
            elif motivo == "sem_saldo":
                await ctx.respond("💸 Você é pobre e não tem dinheiro.")
            else:
                await ctx.respond(f"💣 Argumento inválido: {motivo}")
        except ValueError:
            await ctx.respond("💣 Digite um valor válido, por favor. Isso aí não é um número.")
        except (asyncio.TimeoutError, TimeoutError):
            await ctx.channel.send("E o tempo acabou.")
        except Exception as exc:
            traceback.print_exception(type(exc), exc, exc.__traceback__)
            await ctx.respond("Ocorreu um erro inesperado.")

def setup(bot: Bot):
    bot.add_cog(YenCog(bot=bot, api=os.getenv("APIURL") or env.get("APIURL")))