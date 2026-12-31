from discord.ext import commands
from discord.commands import SlashCommandGroup
from src.__main__ import Bot
from gtts import gTTS
import os
import re

import discord
class Say(commands.Cog):
    def __init__(self, bot: Bot):
        self.bot = bot
    utilsGroup = SlashCommandGroup("utils", "Utils Command")
    
    @utilsGroup.command(name="audio",description="Make The Audio with your message")
    async def sl_say_audio(self, ctx: discord.ApplicationContext, * ,message: str, quiet: bool):
        await ctx.respond(ephemeral=True, content="👑 Sua Mensagem foi entregue faz bom uso de vossa consequencia...👑")
        gtts = gTTS(text=message, lang="pt")
        gtts.save("message.mp3") 
        file = discord.File("message.mp3")
        try:
            if quiet:
                await ctx.channel.send(file=file) 
            else:
                
                await ctx.channel.send(content="💬 Alguem das profudezas disse...💬", file=file) 
                
                os.remove("message.mp3") 
        except Exception as err:
            if not quiet:
                await ctx.channel.send("💀 Alguem das profudezas tentou se comunicar com você... e não teve exito. A mensagem é perdida para sempre... 💀")
                print(err)
            
    @utilsGroup.command(name="say", description="Say Anything In the chat")
    async def sl_base_say(self, ctx: discord.ApplicationContext, * , message: str, quiet: bool):
        try:
            await ctx.respond(ephemeral=True, content=f"📧 Sua Carta foi entregue, tome cuidado a contactar seres desse mundo vulgo membros do {ctx.guild.name} 📧")
            if quiet:
                await ctx.channel.send(content=f"{message}") 
            else:
                
                await ctx.channel.send(content=f"💬 Alguem das profudezas disse...💬\n\n **{message}**") 
        except Exception as err:
            if not quiet:
                await ctx.channel.send("☠️...A tentativa de comunicação falhou...☠️")
                print(err)

    def converter_mencoes(self, texto: str, guild: discord.Guild) -> str:
        if not guild:
            return texto

        palavras = re.findall(r"@(\S+)", texto)
        for termo in palavras:
            # Remove o #0000 caso seja um bot (ex: Loritta#0219 -> Loritta)
            nome_limpo = termo.split("#")[0].lower()
            
            membro = discord.utils.find(
                lambda m: (
                    m.name.lower() == nome_limpo
                    or m.display_name.lower() == nome_limpo
                    or (m.global_name and m.global_name.lower() == nome_limpo)
                ),
                guild.members
            )
            if membro:
                texto = texto.replace(f"@{termo}", membro.mention)
                
        return texto

# Dentro da sua Cog:
    @utilsGroup.command(name="echo", description="Echo Command")
    async def cmd_ssay(
        self, 
        ctx: discord.ApplicationContext, 
        msg: str,
        user: discord.User = None, 
        name: str = None, 
        avatar: discord.Attachment = None
    ):
        # Evita o erro "O aplicativo não respondeu"
        await ctx.defer(ephemeral=True)
        
        superbot = {}

        if name and avatar:
            if avatar.filename.lower().endswith(("jpeg", "png", "jpg", "gif")):
                superbot = {"name": name, "avatar": avatar.url}
            else:
                return await ctx.followup.send(ephemeral=True, content="Arquivo inválido!")
                            
        elif user:
            superbot = {"name": user.display_name, "avatar": user.display_avatar.url}
        else:
            superbot = {"name": ctx.author.display_name, "avatar": ctx.author.display_avatar.url}

        msg_formatada = self.converter_mencoes(msg, ctx.guild)

        webhook = await ctx.channel.create_webhook(name="Becca Web")
        
        await webhook.send(
            content=msg_formatada, 
            username=superbot["name"], 
            avatar_url=superbot["avatar"],
            allowed_mentions=discord.AllowedMentions(users=True, roles=True, everyone=False)
        )
        
        await webhook.delete()
        # Como usamos ctx.defer(), a resposta final deve usar ctx.followup.send()
        await ctx.followup.send(ephemeral=True, content="Enviado!")
        @commands.command(name="audio",description="audio")
        async def cmd_say_audio(self, ctx: commands.Context, * ,message: str):
            try:
                gtts = gTTS(text=message, lang="pt")
                gtts.save("message.mp3") 
                file = discord.File("message.mp3")
                await ctx.channel.send(content="💬 Alguem das profudezas disse...💬\n\nDica de Entidade caso você precise não anunciar que foi enviado a mensagem utilize slash commands ou comandos de /, eles vão tá nomeado como /utils audio você precisa fornecer se quer ser silencioso ou quer abrir a portas para as pesssoas que recebeu a mensagem, isso se deve a limitaçoes do discord e por pura preguiça de quem escreveu essa linha", file=file) 
                
                await ctx.message.delete()
                
                os.remove("message.mp3") 
            except Exception as err:
                print(err)
                await ctx.channel.send("💀 Alguem das profudezas tentou se comunicar com você... e não teve exito. A mensagem é perdida para sempre... 💀")
    
    @commands.command(name="say", description="say command")
    async def cmd_base_say(self, ctx: commands.Context, *, message: str):
        try:
            await ctx.message.delete()
            await ctx.channel.send(content=f"{message}") 
        except Exception as err:
            print(err)
            await ctx.channel.send("☠️...A tentativa de comunicação falhou...☠️")

    # make this after
    #@commands.command(name="avatar", description="avatar command")
    #async def cmd_avatar(self, ctx: commands.Context, *, user: discord.User = None):
        #if user:
        #    target = user
        #else: 
        #    target = ctx.author
            
        #embed = discord.Embed(title="Esse é seu receptaculo...", description="Irei Julga")
        
             
def setup(bot: Bot):
    bot.add_cog(Say(bot))
