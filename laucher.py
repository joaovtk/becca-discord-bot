import os
import asyncio
import sqlite3
import datetime
import random

import requests
import discord
from discord.ext import tasks
from dotenv import dotenv_values

from src.__main__ import Bot
from app import keep_alive  # <--- Importa o servidor separado

env = dotenv_values(".env")
token = os.getenv("TOKEN") or env.get("TOKEN")
DB_PATH = "db/wordle.db"


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS daily (word TEXT, date TEXT)")
    con.commit()
    con.close()


def save_daily_word(new_word: str, today_str: str):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("SELECT word, date FROM daily WHERE date = ?", (today_str,))
    existing = cur.fetchone()

    if not existing:
        cur.execute("INSERT INTO daily VALUES (?, ?)", (new_word, today_str))
        print(f"Palavra criada para {today_str}: {new_word}")

    con.commit()
    con.close()


async def main():
    if not token or len(token.strip()) < 10:
        raise ValueError("ERRO FATAL: Token inválido.")

    keep_alive()  # <--- Inicia o servidor em segundo plano
    init_db()
    print("Token detectado. Iniciando o Pycord...")

    bot = Bot()

    @tasks.loop(hours=2)
    async def status_legais():
        if bot.ws is None:
            return

        msg = [
            "Vai no GitHub, joaovtk, e, por favor, me ajuda no buy coffee. Eu passo fome. A situação está triste, que estou tendo que reciclar status.",
            "Já é final de dezembro, Natal chegando. Silk Song lançou e GTA 6 lançou, e não me terminaram ainda.",
            "Na opinião do meu dev, o Goty do ano passado foi merecido. Aguardo informações para o próximo Goty.",
            "Quando sai recomp para ps4 e switch de ia para becca ?",
            "Vibecodders vs. programadores: quem vence ?",
            "Meu programador não terminou ainda, pois está proclamando até para ver Hextatombe e segredo na floresta.",
            "Obrigado. https://quillbot.com meu programador é analfabeto e não sabe usar teclado 60% ainda.",
            "Fico no aguardo de novas frases.",
            "Status reciclado.",
            "OIE posso entrosar ?",
            "Fica quieta, beca, estou cozinhando.",
            "Já fazem 7 anos e eu ainda não estou completa.", 
            "Vai no GitHub, joaovtk, e, por favor, me ajuda no buy coffee. Eu passo fome. Tive um dejavu do nada",
            "Hero; On a plastic horse; Fighting like it's real; With a cardboard sword, musica boa."
        ]
        print("EXEC")
        await bot.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.listening,
                name=random.choice(msg),
            )
        )
    @tasks.loop(hours=24)
    async def fotos_legais():
        if bot.ws is None:
            return  
        if env["STATUS"] == "D":
            foto = "https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/img-1796769926825.png"
            response = requests.get(url=foto)
            await bot.user.edit(avatar=response.content)
        else: 

            foto = ""
            special_date = [
                "https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/avatarnatal",
                "https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/avatarpride",
                "https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/avatarspooky",
                "https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/avatarhappy"
            ]
            normal_avatar = [
                "https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/avatar",
                "https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/avatar2",
                "https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/avatar3",
                "https://xz5dltiz2uobroak.public.blob.vercel-storage.com/discord/avatar4"
            ]
    
            today = datetime.datetime.today()  
            if today.month == 1:
                foto = ""
            elif today.month == 6:
                foto = special_date[1]
            elif today.month == 10 and today.day == 4:
                foto = special_date[3]
            elif today.month == 10 and today.day > 4:
                foto = special_date[2]
            elif today.month == 12:
                foto = special_date[0]
            else:
                foto = random.choice(normal_avatar)


            response = requests.get(url=foto)
            await bot.user.edit(avatar=response.content)


    @status_legais.before_loop
    async def antes_status_legais():
        await bot.wait_until_ready()



    await bot.load_command_extensions("src.commands")
    if not status_legais.is_running():
        status_legais.start()

    if not fotos_legais.is_running():
        fotos_legais.start()

    await bot.start(token.strip())



if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nBot desligado com sucesso.")