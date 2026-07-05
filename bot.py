import discord
from discord.ext import commands
import sqlite3

class TechSupportBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True 
        
        super().__init__(command_prefix='!', intents=intents)

        self.tech_support_mode = False

bot = TechSupportBot()

@bot.event
async def on_ready():
    if bot.user:
        print(f'Success! {bot.user.name} has woken up and is online!')

@bot.command()
async def ping(ctx):
    await ctx.send('Pong! I am alive and working.')

@bot.command()
async def support(ctx, action: str):
    action = action.lower()
    
    if action == "on":
        bot.tech_support_mode = True
        await ctx.send("**Support Mode ON:** All tech support commands are now UNLOCKED. Type commands from '!bir' to 'oniki'. 'ğ, ü, ş, ı, İ, ö, ç' is illegal. Type '!supportification' to continue.")
        
    elif action == "off":
        bot.tech_support_mode = False
        await ctx.send("**Support Mode OFF:** Tech support commands are now LOCKED.")
        
    else:
        await ctx.send("❓ I didn't understand that. Please use `!support on` or `!support off`.")

@bot.command()
async def supportification(ctx):
    await ctx.send("")

@bot.command()
async def bir(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed. Type `!togglesupport` to open it.")
    
    await ctx.reply("")

@bot.command()
async def iki(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed.")
    
    await ctx.reply("")

@bot.command()
async def uc(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed.")
    
    await ctx.reply("")

@bot.command()
async def dort(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed.")
    
    await ctx.reply("")

@bot.command()
async def bes(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed.")
    
    await ctx.reply("")

@bot.command()
async def alti(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed.")
    
    await ctx.reply("")

@bot.command()
async def yedi(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed.")
    
    await ctx.reply("")

@bot.command()
async def sekiz(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed.")
    
    await ctx.reply("")

@bot.command()
async def dokuz(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed.")
    
    await ctx.reply("")

@bot.command()
async def on(ctx):
    if bot.tech_support_mode == False:
        return await ctx.send("❌ Tech support is currently closed.")
    
    await ctx.reply("")

if __name__ == '__main__':
    TOKEN = 'N0'
    
    try:
        bot.run(TOKEN)
    except discord.errors.LoginFailure:
        print("Error: Invalid token passed. Please check your bot token.")
