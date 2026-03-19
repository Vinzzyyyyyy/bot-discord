from settings import *

@bot.tree.command(name="changelogs", description="Check Bot Update Logs")
@app_commands.checks.cooldown(1, 3, key=lambda i: (i.guild_id, i.user.id))
async def cl(interaction:discord.Interaction):
    await interaction.response.defer()
    em = discord.Embed(description="## BOT CHANGELOGS:\n```ansi\n[2;31m[/][0m Removed Help Command (/help)\n[2;32m[/][0m Rework All Panel\n    [2;32m[+][0m Anti  Bypass Keys\n    [2;33m[-][0m Logs  Redeem Key\n    [2;33m[-][0m Claim Role Bug\n[2;32m[+][0m Rewrite All Commands\n[2;32m[-][0m Update Database\n```",color=BlueColor)
    em.set_footer(text="Version 1.5")
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await interaction.followup.send(embed=em)