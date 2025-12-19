import discord
from discord.ext import commands

# --- BOT SETUP ---
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='-', intents=intents)

# --- BOT READY EVENT ---
@bot.event
async def on_ready():
    print(f'{bot.user} Is Alive !')

# =========================
# COMMANDS
# =========================

@bot.command()
async def Deku(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451582834551689216/MedalTVRoblox20251219150435250--edit-de27.mp4?ex=6946b35c&is=694561dc&hm=b9b45c5f191553cb20e763ad4733d90fac5cead0345d7c204f1e16342de852ba&")

@bot.command()
async def DekuV2(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451582878147280928/MedalTVRoblox20251219144847528-tr-edit.mp4?ex=6946b367&is=694561e7&hm=ffb862c2d9eb0c49ded2e64c538eedb436330b0e040d03f4d3d457ffa39f92fc&")

@bot.command()
async def Stain(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583059366379654/MedalTVRoblox20251219150645185--edit-8d66.mp4?ex=6946b392&is=69456212&hm=4d837f5922f09234f4799ffac0d6f4816d8ef0c8f0586b9944f7a8e862c92f1d&")

@bot.command()
async def StainV2(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583079473873099/MedalTVRoblox20251219145356143-tr-edit.mp4?ex=6946b397&is=69456217&hm=e5c9a4e8c1e9d5a80c2d2bcfd61008841cc8b950465b2bf992c4c633df0df25f&")

@bot.command()
async def Dabi(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583244284989622/MedalTVRoblox20251219152022809--edit-13cc.mp4?ex=6946b3be&is=6945623e&hm=8006ed68c6917aafc4b548aed34b73207f9802b3d1316833e5d3b9e8124c5da3&")

@bot.command()
async def DabiV2(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583266095108096/MedalTVRoblox20251219145600765-tr-edit.mp4?ex=6946b3c3&is=69456243&hm=64ac5b75c9fb6392706b324df46312fca6624ceab7477ebcae5c16f0c0cdcf3c&")

@bot.command()
async def Shoto(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583336072872030/MedalTVRoblox20251219145825174-tr-edit.mp4?ex=6946b3d4&is=69456254&hm=a52031d56b4d6366d6e6537dff266c768890162d0605be429aa536a8f50f75e6&")

@bot.command()
async def ShotoV2(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583482991087793/MedalTVRoblox20251219152453284-tr-edit.mp4?ex=6946b3f7&is=69456277&hm=59659b5298ea38d3259e954ec00addad173a4310493cf3619e416575444603a5&")

@bot.command()
async def Bakugo(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583596967235584/MedalTVRoblox20251219151847420-tr-edit.mp4?ex=6946b412&is=69456292&hm=e736d99ff9bdaaaa537cb58d1bd7144c749a1f91712422f3cec3edb8c9842de2&")

@bot.command()
async def Shigaraki(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583675744391188/MedalTVRoblox20251219150647782-tr-edit.mp4?ex=6946b425&is=694562a5&hm=270569a4c3e5f2f76bccd19a807ce6998d59c0d46956b1de530aebbb25db2e65&")

@bot.command()
async def Iida(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583728273985586/MedalTVRoblox20251219144650686--edit-ecfe.mp4?ex=6946b431&is=694562b1&hm=c06e51faf2b1f9b708efea68ade807fab9ec9f8c575fb99e3170ed7038ed2647&")

@bot.command()
async def Overhaul(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583849233387614/MedalTVRoblox20251219150502586-tr-edit.mp4?ex=6946b44e&is=694562ce&hm=9d7d8b18080d60c1de279ba5bb3c545153a9fb13a4e284eb7977b50ae13b5abe&")

@bot.command()
async def Hawks(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451583907555180624/MedalTVRoblox20251219152826649-tr-edit.mp4?ex=6946b45c&is=694562dc&hm=d12ea8781ce515a63c09fbe523c917c2cbbb817e68972fbc8a377fe11695d9d2&")

@bot.command()
async def Warp(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1451582118412156939/1451584965639802993/MedalTVRoblox20251219144650686--edit-ecfe.mp4?ex=6946b558&is=694563d8&hm=c856b377562124cfd8fe105edcb399191e6619999cabd0f8392f3ed0da32d6e1&")

# --- RUN BOT ---
bot.run("")
