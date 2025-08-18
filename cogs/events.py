import discord
from discord.ext import commands

class Events(commands.Cog):
    """イベントハンドラー"""
    
    def __init__(self, bot):
        self.bot = bot
        self.ALLOWED_CHANNEL_ID = 1396487307942559754
    
    @commands.Cog.listener()
    async def on_member_join(self, member):
        """新しいメンバーが参加した時"""
        channel = self.bot.get_channel(self.ALLOWED_CHANNEL_ID)
        if channel:
            embed = discord.Embed(
                title="新しいメンバーが参加しました！",
                description=f"{member.mention}さん、{member.guild.name}へようこそ！",
                color=0x00ff00
            )
            embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
            await channel.send(embed=embed)
    
    @commands.Cog.listener()
    async def on_member_remove(self, member):
        """メンバーが退出した時"""
        channel = self.bot.get_channel(self.ALLOWED_CHANNEL_ID)
        if channel:
            embed = discord.Embed(
                title="メンバーが退出しました",
                description=f"{member.name}さんが{member.guild.name}から退出しました。",
                color=0xff0000
            )
            await channel.send(embed=embed)
    
    @commands.Cog.listener()
    async def on_message(self, message):
        """メッセージが送信された時"""
        if message.author.bot:
            return
        
        # 特定のチャンネルでのみ反応
        if message.channel.id != self.ALLOWED_CHANNEL_ID:
            return
            
        # 特定のキーワードに反応
        content = message.content.lower()
        if 'おはよう' in content:
            await message.add_reaction('🌅')
        elif 'おやすみ' in content:
            await message.add_reaction('🌙')
        elif 'ありがとう' in content:
            await message.add_reaction('❤️')

async def setup(bot):
    await bot.add_cog(Events(bot))