from datetime import datetime

import discord
from discord.ext import commands
from src.__main__ import Bot
import requests
from dotenv import dotenv_values
#from funcs.AchievementEngine import AchievementEngine
import json
import time

#engine = AchievementEngine()

env = dotenv_values(".env")


class Ping(commands.Cog):
    def __init__(self, bot: Bot):
        self.bot = bot
    @commands.command(name="ping", description="says pong", aliases=["pong"])
    async def cmd_ping(self, ctx: commands.Context):
        try:
            begin = time.perf_counter()
            ms = round(ctx.bot.latency * 1000)
            msg = await ctx.reply(f"Analisando...")
            end = time.perf_counter()
            api_ping = round((end - begin) * 1000)
            await msg.edit(content=f"PONG 🏓 __**{ms}ms**__ Do bot, dado esse cálculo em tempo real, pois eu tenho controle de mim.\n\nPING? 🏓 __**{api_ping} ms**__ Da API do Discord, tirada direto do nosso instituto de cálculos de ping. ")
        except Exception as err:
            print(err)
            await ctx.reply("Houve um erro na execução")


def setup(bot: Bot):
    bot.add_cog(Ping(bot))
