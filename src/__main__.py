import os
import discord
from discord.ext import commands
from dotenv import dotenv_values


class Bot(commands.Bot):
    """Main Class"""

    def __init__(self):
        self.env = dotenv_values(".env")
        prefix = "<>" if self.env.get("STATUS") == "D" else ";"

        super().__init__(
            command_prefix=prefix,
            intents=discord.Intents.all(),
        )



    async def load_command_extensions(self, package: str = "src.commands", folder: str = "src/commands"):
        if hasattr(self, "load_extensions"):
            self.load_extensions(package)
            return

        for root, _, files in os.walk(folder):
            for filename in files:
                if filename.endswith(".py") and not filename.startswith("_"):
                    rel = os.path.relpath(os.path.join(root, filename), folder)
                    module = rel[:-3].replace(os.sep, ".")
                    await self.load_extension(f"{package}.{module}")
        self.auto_sync_commands = True
        print("Slash commands sincronizados!")
    async def on_ready(self):


            

      
        print(f"Bot conectado como {self.user}!")