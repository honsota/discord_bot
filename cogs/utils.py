import discord
from discord.ext import commands
import random
import datetime

class Utils(commands.Cog):
    """ユーティリティコマンド"""
    
    def __init__(self, bot):
        self.bot = bot
        self.ALLOWED_CHANNEL_ID = 1396487307942559754
    
    @commands.command(name='roll')
    async def roll_dice(self, ctx, dice: str = "1d6"):
        """サイコロを振る (例: !roll 2d20)"""
        if ctx.channel.id != self.ALLOWED_CHANNEL_ID:
            return
        try:
            rolls, limit = map(int, dice.split('d'))
            if rolls > 100 or limit > 1000:
                await ctx.send("数値が大きすぎます！")
                return
            
            results = [random.randint(1, limit) for _ in range(rolls)]
            total = sum(results)
            
            embed = discord.Embed(title="🎲 サイコロの結果", color=0x00ff00)
            embed.add_field(name="ダイス", value=dice, inline=True)
            embed.add_field(name="結果", value=str(results), inline=True)
            embed.add_field(name="合計", value=str(total), inline=True)
            
            await ctx.send(embed=embed)
        except ValueError:
            await ctx.send("正しい形式で入力してください (例: 1d6, 2d20)")
    
    @commands.command(name='choose')
    async def choose(self, ctx, *choices):
        """選択肢からランダムに選ぶ"""
        if ctx.channel.id != self.ALLOWED_CHANNEL_ID:
            return
        if not choices:
            await ctx.send("選択肢を入力してください！")
            return
        
        choice = random.choice(choices)
        embed = discord.Embed(title="🎯 選択結果", color=0xff9900)
        embed.add_field(name="選択肢", value=", ".join(choices), inline=False)
        embed.add_field(name="結果", value=choice, inline=False)
        
        await ctx.send(embed=embed)
    
    @commands.command(name='user')
    async def user_info(self, ctx, member: discord.Member = None):
        """ユーザー情報を表示"""
        if ctx.channel.id != self.ALLOWED_CHANNEL_ID:
            return
        member = member or ctx.author
        
        embed = discord.Embed(title=f"{member.display_name}の情報", color=member.color)
        embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
        embed.add_field(name="ユーザー名", value=str(member), inline=True)
        embed.add_field(name="ID", value=member.id, inline=True)
        embed.add_field(name="アカウント作成日", value=member.created_at.strftime("%Y-%m-%d"), inline=True)
        embed.add_field(name="サーバー参加日", value=member.joined_at.strftime("%Y-%m-%d"), inline=True)
        embed.add_field(name="ロール", value=", ".join([role.name for role in member.roles[1:]]) or "なし", inline=False)
        
        await ctx.send(embed=embed)
    
    @commands.command(name='server')
    async def server_info(self, ctx):
        """サーバー情報を表示"""
        if ctx.channel.id != self.ALLOWED_CHANNEL_ID:
            return
        guild = ctx.guild
        
        embed = discord.Embed(title=guild.name, color=0x9932cc)
        embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
        embed.add_field(name="サーバーID", value=guild.id, inline=True)
        embed.add_field(name="作成日", value=guild.created_at.strftime("%Y-%m-%d"), inline=True)
        embed.add_field(name="オーナー", value=guild.owner, inline=True)
        embed.add_field(name="メンバー数", value=guild.member_count, inline=True)
        embed.add_field(name="チャンネル数", value=len(guild.channels), inline=True)
        embed.add_field(name="ロール数", value=len(guild.roles), inline=True)
        
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Utils(bot))