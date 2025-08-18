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
    
    @commands.command(name='members')
    async def list_members(self, ctx, limit: int = 20):
        """サーバーメンバー一覧を表示 (例: !members 50)"""
        if ctx.channel.id != self.ALLOWED_CHANNEL_ID:
            return
            
        guild = ctx.guild
        members = list(guild.members)
        
        # 制限値のチェック
        if limit > 100:
            await ctx.send("表示可能な最大数は100人です。")
            return
        if limit < 1:
            await ctx.send("1以上の数値を指定してください。")
            return
            
        # メンバーを参加日順でソート（新しい順）
        members_sorted = sorted(members, key=lambda m: m.joined_at, reverse=True)
        
        # 指定された数だけ取得
        members_to_show = members_sorted[:limit]
        
        # Embedを作成
        embed = discord.Embed(
            title=f"👥 {guild.name} メンバー一覧",
            description=f"総メンバー数: {len(members)}人 (表示: {len(members_to_show)}人)",
            color=0x3498db
        )
        
        # メンバー情報を文字列として構築
        member_list = []
        for i, member in enumerate(members_to_show, 1):
            # ボットかどうかの表示
            bot_indicator = "🤖" if member.bot else "👤"
            # オンライン状況
            status_indicator = {
                discord.Status.online: "🟢",
                discord.Status.idle: "🟡", 
                discord.Status.dnd: "🔴",
                discord.Status.offline: "⚫"
            }.get(member.status, "❓")
            
            # 参加日
            joined = member.joined_at.strftime("%Y-%m-%d") if member.joined_at else "不明"
            
            member_info = f"{i}. {bot_indicator}{status_indicator} {member.display_name} (`{member.name}`) - {joined}"
            member_list.append(member_info)
        
        # メンバーリストを分割して表示（Discord の文字数制限対応）
        chunk_size = 20  # 1つのEmbedフィールドあたりのメンバー数
        for i in range(0, len(member_list), chunk_size):
            chunk = member_list[i:i + chunk_size]
            field_name = f"メンバー {i+1}-{min(i+chunk_size, len(member_list))}"
            field_value = "\n".join(chunk)
            
            # フィールド値が1024文字を超える場合の対処
            if len(field_value) > 1024:
                # さらに小さく分割
                smaller_chunks = [chunk[j:j+10] for j in range(0, len(chunk), 10)]
                for k, smaller_chunk in enumerate(smaller_chunks):
                    smaller_field_name = f"{field_name} ({k+1})"
                    smaller_field_value = "\n".join(smaller_chunk)
                    embed.add_field(name=smaller_field_name, value=smaller_field_value, inline=False)
            else:
                embed.add_field(name=field_name, value=field_value, inline=False)
        
        # フッター情報
        embed.set_footer(text=f"🟢オンライン 🟡離席中 🔴取り込み中 ⚫オフライン 🤖ボット")
        
        await ctx.send(embed=embed)
    
    @commands.command(name='online')
    async def list_online_members(self, ctx):
        """オンラインメンバーのみ表示"""
        if ctx.channel.id != self.ALLOWED_CHANNEL_ID:
            return
            
        guild = ctx.guild
        online_members = [m for m in guild.members if m.status != discord.Status.offline]
        
        embed = discord.Embed(
            title=f"🟢 {guild.name} オンラインメンバー",
            description=f"オンライン: {len(online_members)}人 / 総メンバー: {len(guild.members)}人",
            color=0x2ecc71
        )
        
        if not online_members:
            embed.add_field(name="結果", value="現在オンラインのメンバーはいません。", inline=False)
        else:
            # ステータス別に分類
            status_groups = {
                discord.Status.online: [],
                discord.Status.idle: [],
                discord.Status.dnd: []
            }
            
            for member in online_members:
                if member.status in status_groups:
                    status_groups[member.status].append(member)
            
            # 各ステータスグループを表示
            status_names = {
                discord.Status.online: "🟢 オンライン",
                discord.Status.idle: "🟡 離席中", 
                discord.Status.dnd: "🔴 取り込み中"
            }
            
            for status, members in status_groups.items():
                if members:
                    member_names = [f"{'🤖' if m.bot else '👤'} {m.display_name}" for m in members[:15]]
                    if len(members) > 15:
                        member_names.append(f"...他{len(members)-15}人")
                    
                    embed.add_field(
                        name=f"{status_names[status]} ({len(members)}人)",
                        value="\n".join(member_names),
                        inline=True
                    )
        
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Utils(bot))