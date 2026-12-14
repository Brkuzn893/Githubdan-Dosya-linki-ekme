import discord
from discord.ext import commands

import config
import logic

intents = discord.Intents.default()
intents.message_content = True  # Developer Portal'da da açılmalı

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    allowed_mentions=discord.AllowedMentions.none(),
)


@bot.event
async def on_ready():
    print(f"{bot.user} olarak giriş yapıldı.")


@bot.command()
async def dosya(ctx, *, isim: str = ""):
    """Kullanım: !dosya"""
    link = logic.link_bul(isim)

    if link:
        await ctx.send(link)
    else:
        await ctx.send(f"Dosya adını yaz: `!dosya isim`\nMevcut dosyalar: {logic.dosya_listesi()}")


if __name__ == "__main__":
    bot.run(config.DISCORD_TOKEN)
