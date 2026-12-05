import discord
from discord.ext import commands
import os, random
from mode import get_class
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            await ctx.send(f"Menyimpan gambar ke ./{attachment.filename}")
            result = get_class(model_path="/keras_model.h5", label_path="label.txt", image_path=f"./{attachment.filename}")
            if result == "husky":
                await ctx.send("Hasil AI menunjukan", result[0])
                await ctx.send("ini adalah anjing husky, lebih tepat Siberian Husky")
            elif result == "german shepard":
                 await ctx.send("Hasil AI menunjukan", result[1])
                 await ctx.send("ini adalah anjing German Shepard")
            elif result == "golden retreiver":
                await ctx.send("Hasil AI menunjukan", result[2])
                await ctx.send("ini adalah anjing  Golden Retreiver")
            elif result == "beagle":
                await ctx.send("Hasil AI menunjukan", result[3])
                await ctx.send("ini adalah anjing Beagle")
            elif result == "pug":
                await ctx.send("Hasil AI menunjukan", result[4])
                await ctx.send("ini adalah anjing Pug")

    else:
            await ctx.send("Anda lupa mengunggah gambar :(")


bot.run()
