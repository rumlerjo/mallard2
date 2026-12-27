import os
from discord import Intents, SelectOption
from discord.ext.commands import Bot
from pymongo import AsyncMongoClient
from beanie import init_beanie
from DatabaseModels import model_list
from Cogs import cog_list, PersistentRoleView

# Create as subclass to get everything on the same event loop
class Mallard(Bot):
    async def setup_hook(self):
        dummy_options = [SelectOption(label="Loading", value="0")]
        self.add_view(PersistentRoleView(options=dummy_options))

        mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/mallard")
        db = AsyncMongoClient(mongo_uri)
        await init_beanie(database=db.mallard, document_models=model_list)

        for cog in cog_list:
            await self.add_cog(cog(self))

intents = Intents.default()
intents.message_content = True

bot = Mallard(command_prefix="^", intents=intents)

token = os.getenv("DISCORD_TOKEN")
if not token:
    with open("./token.txt", "r", encoding="utf-8") as f:
        token = f.read().strip()

bot.run(token)