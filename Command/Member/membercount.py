from settings import *

@bot.tree.command(name="membercount",description="Check Total Member In Server")
@app_commands.checks.cooldown(1, 3, key=lambda i: (i.guild_id, i.user.id))
async def membercount(interaction:discord.Interaction):
    await interaction.response.defer()
    em = discord.Embed(title="Total Member", color=BlueColor)
    em.add_field(name="", value=f"{interaction.guild.member_count}")
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await interaction.followup.send(embed=em, ephemeral=False)