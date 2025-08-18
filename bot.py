import discord
from discord.ext import commands
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix='!', intents=intents)

ALLOWED_CHANNEL_ID = 1396487307942559754

async def load_cogs():
    """Cogを読み込む"""
    try:
        await bot.load_extension('cogs.utils')
        await bot.load_extension('cogs.events')
        print("All cogs loaded successfully!")
    except Exception as e:
        print(f"Failed to load cogs: {e}")

@bot.event
async def on_ready():
    print(f'{bot.user.name} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} guilds')
    await load_cogs()

@bot.command(name='ping')
async def ping(ctx):
    """簡単なpingコマンド"""
    if ctx.channel.id != ALLOWED_CHANNEL_ID:
        return
    latency = round(bot.latency * 1000)
    await ctx.send(f'Pong! レイテンシ: {latency}ms')

@bot.command(name='hello')
async def hello(ctx):
    """挨拶コマンド"""
    if ctx.channel.id != ALLOWED_CHANNEL_ID:
        return
    await ctx.send(f'こんにちは、{ctx.author.mention}さん！')

@bot.command(name='info')
async def info(ctx):
    """ボットの情報を表示"""
    if ctx.channel.id != ALLOWED_CHANNEL_ID:
        return
    embed = discord.Embed(title="ボット情報", color=0x00ff00)
    embed.add_field(name="サーバー数", value=len(bot.guilds), inline=True)
    embed.add_field(name="ユーザー数", value=len(bot.users), inline=True)
    embed.add_field(name="レイテンシ", value=f"{round(bot.latency * 1000)}ms", inline=True)
    await ctx.send(embed=embed)

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("そのコマンドは見つかりません。")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("必要な引数が不足しています。")
    else:
        await ctx.send(f"エラーが発生しました: {str(error)}")

if __name__ == '__main__':
    token = os.getenv('DISCORD_TOKEN')
    if token is None:
        print("DISCORD_TOKENが設定されていません。.envファイルを確認してください。")
    else:
        bot.run(token)